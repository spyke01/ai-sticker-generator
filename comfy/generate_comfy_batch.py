import csv
import json
import os
import time
import argparse
from pathlib import Path
from typing import Any, Dict, Optional

import requests

COMFY_URL = os.environ.get("COMFY_URL", "http://127.0.0.1:8000")

NEGATIVE_BASE = (
    "Avoid tall or stretched silhouettes; avoid bell-shaped or helmet-like domes; "
    "avoid rigid geometry; avoid sharp angles; avoid stone, concrete, or chalk textures; "
    "avoid pale or desaturated greens; avoid neon colors; avoid exaggerated cartoon expressions; "
    "avoid chibi styling; avoid cluttered interiors; avoid horror or grotesque elements; "
    "avoid logos or brand marks."
)

WORKFLOW_PATH = Path("workflow_api.json")
OUT_DIR = Path("out")
META_DIR = Path("meta")

def fill_template(template: str, row: Dict[str, str]) -> str:
    def g(k: str, default: str = "") -> str:
        return (row.get(k) or default).strip()

    p = template
    p = p.replace("[INTERNAL_PRIMARY]", g("internal_primary"))
    p = p.replace("[INTERNAL_SECONDARY]", g("internal_secondary", "air bubbles only"))
    p = p.replace("[MOUTH_STYLE]", g("mouth_style", "tiny neutral straight line"))
    p = p.replace("[EMOTIONAL_STATE]", g("emotional_state", "calm and focused"))
    p = p.replace("[POSE_PROP_CONTEXT]", g("pose_prop_context"))
    return p

def find_node_by_class(workflow: Dict[str, Any], class_type: str) -> Optional[str]:
    # workflow["nodes"] is a list of nodes with "id", "type", etc.
    for node in workflow.get("nodes", []):
        if node.get("type") == class_type:
            return str(node["id"])
    return None

def set_text(workflow: Dict[str, Any], node_id: str, text: str):
    # Find the node in the nodes array and update its widgets_values
    for node in workflow.get("nodes", []):
        if str(node["id"]) == node_id:
            # For CLIPTextEncode, the text is in widgets_values[0]
            if node.get("type") == "CLIPTextEncode":
                node["widgets_values"][0] = text
            break

def set_sampler_params(workflow: Dict[str, Any], ksampler_id: str, row: Dict[str, str]):
    # Find the KSampler node and update its widgets_values
    for node in workflow.get("nodes", []):
        if str(node["id"]) == ksampler_id and node.get("type") == "KSampler":
            def num(name: str, default: float) -> float:
                v = row.get(name)
                return float(v) if v and v.strip() else default

            def integer(name: str, default: int) -> int:
                v = row.get(name)
                return int(v) if v and v.strip() else default

            def string(name: str, default: str) -> str:
                v = row.get(name)
                return v.strip() if v and v.strip() else default

            seed_val = row.get("seed", "").strip()
            if seed_val:
                seed = int(seed_val)
            else:
                seed = int(time.time() * 1000) % 2_147_483_647

            # KSampler widgets_values: [seed, control_after_generate, steps, cfg, sampler_name, scheduler, denoise]
            node["widgets_values"] = [
                seed,
                "randomize",  # control_after_generate
                integer("steps", 28),
                num("cfg", 5.0),
                string("sampler", "dpmpp_2m"),
                string("scheduler", "karras"),
                num("denoise", 1.0)
            ]
            break

def set_latent_size(workflow: Dict[str, Any], latent_id: str, row: Dict[str, str]):
    # Find the EmptyLatentImage node and update its widgets_values
    for node in workflow.get("nodes", []):
        if str(node["id"]) == latent_id and node.get("type") == "EmptyLatentImage":
            def integer(name: str, default: int) -> int:
                v = row.get(name)
                return int(v) if v and v.strip() else default

            # EmptyLatentImage widgets_values: [width, height, batch_size]
            node["widgets_values"] = [
                integer("width", 1024),
                integer("height", 1024),
                1  # batch_size
            ]
            break

def convert_workflow_to_prompt(workflow: Dict[str, Any]) -> Dict[str, Any]:
    """Convert ComfyUI workflow format to prompt format for API submission"""
    prompt = {}
    
    for node in workflow.get("nodes", []):
        node_id = str(node["id"])
        prompt[node_id] = {
            "class_type": node["type"],
            "inputs": {}
        }
        
        # Handle inputs from links and widgets
        inputs = prompt[node_id]["inputs"]
        
        # Add widget values as inputs
        if "widgets_values" in node and node["widgets_values"]:
            # Map widget values to input names based on node type
            if node["type"] == "CLIPTextEncode":
                inputs["text"] = node["widgets_values"][0]
            elif node["type"] == "KSampler":
                inputs["seed"] = node["widgets_values"][0]
                inputs["steps"] = node["widgets_values"][2]
                inputs["cfg"] = node["widgets_values"][3]
                inputs["sampler_name"] = node["widgets_values"][4]
                inputs["scheduler"] = node["widgets_values"][5]
                inputs["denoise"] = node["widgets_values"][6]
            elif node["type"] == "EmptyLatentImage":
                inputs["width"] = node["widgets_values"][0]
                inputs["height"] = node["widgets_values"][1]
                inputs["batch_size"] = node["widgets_values"][2]
            elif node["type"] == "CheckpointLoaderSimple":
                inputs["ckpt_name"] = node["widgets_values"][0]
            elif node["type"] == "SaveImage":
                inputs["filename_prefix"] = node["widgets_values"][0]
        
        # Handle linked inputs
        for input_def in node.get("inputs", []):
            if "link" in input_def and input_def["link"] is not None:
                # Find the source node and output for this link
                link_id = input_def["link"]
                for link in workflow.get("links", []):
                    if link[0] == link_id:
                        source_node_id = str(link[1])
                        source_output_index = link[2]
                        inputs[input_def["name"]] = [source_node_id, source_output_index]
                        break
    
    return {"prompt": prompt}

def queue_prompt(workflow: Dict[str, Any]) -> str:
    prompt_data = convert_workflow_to_prompt(workflow)
    r = requests.post(f"{COMFY_URL}/prompt", json=prompt_data, timeout=60)
    r.raise_for_status()
    return r.json()["prompt_id"]

def wait_for_result(prompt_id: str) -> Dict[str, Any]:
    # Poll history until prompt is complete
    while True:
        r = requests.get(f"{COMFY_URL}/history/{prompt_id}", timeout=60)
        r.raise_for_status()
        hist = r.json()
        if prompt_id in hist and hist[prompt_id].get("outputs"):
            return hist[prompt_id]
        time.sleep(0.5)

def download_images(history_item: Dict[str, Any], sticker_id: str, output_dir: Path = None):
    # SaveImage node outputs show filenames; fetch from /view
    if output_dir is None:
        output_dir = OUT_DIR
    output_dir.mkdir(parents=True, exist_ok=True)

    outputs = history_item.get("outputs", {})
    saved = 0

    for node_id, node_out in outputs.items():
        if "images" not in node_out:
            continue
        for img in node_out["images"]:
            filename = img["filename"]
            subfolder = img.get("subfolder", "")
            img_type = img.get("type", "output")

            params = {"filename": filename, "subfolder": subfolder, "type": img_type}
            r = requests.get(f"{COMFY_URL}/view", params=params, timeout=120)
            r.raise_for_status()

            out_path = output_dir / f"{sticker_id}_{saved+1}.png"
            out_path.write_bytes(r.content)
            saved += 1

    if saved == 0:
        raise RuntimeError("No images found in ComfyUI history outputs. Ensure workflow ends with SaveImage.")

def main():
    parser = argparse.ArgumentParser(description="Generate images using ComfyUI from stickers CSV")
    parser.add_argument("--character", "-c", default="slime", 
                       help="Character name (default: slime)")
    args = parser.parse_args()
    
    character = args.character
    character_dir = Path("../characters") / character
    
    if not character_dir.exists():
        raise SystemExit(f"Character directory not found: {character_dir}")
    
    template_path = character_dir / "prompt_template.txt"
    if not template_path.exists():
        raise SystemExit(f"Template not found: {template_path}")
    
    template = template_path.read_text(encoding="utf-8")
    base_workflow = json.loads(WORKFLOW_PATH.read_text(encoding="utf-8"))

    # Identify required nodes
    pos_id = find_node_by_class(base_workflow, "CLIPTextEncode")
    if not pos_id:
        raise RuntimeError("Could not find CLIPTextEncode node for positive prompt.")
    # If you have two CLIPTextEncode nodes, we’ll pick the first.
    # You can hard-code IDs later for precision.
    # We’ll locate negative CLIPTextEncode as the second occurrence.
    clip_ids = []
    for node in base_workflow.get("nodes", []):
        if node.get("type") == "CLIPTextEncode":
            clip_ids.append(str(node["id"]))
    if len(clip_ids) < 2:
        raise RuntimeError("Workflow needs TWO CLIPTextEncode nodes: positive and negative.")
    pos_id, neg_id = clip_ids[0], clip_ids[1]

    ksampler_id = find_node_by_class(base_workflow, "KSampler")
    latent_id = find_node_by_class(base_workflow, "EmptyLatentImage")
    if not ksampler_id or not latent_id:
        raise RuntimeError("Workflow must include KSampler and EmptyLatentImage nodes.")

    # Update output directories to include character
    character_out_dir = OUT_DIR / character
    character_meta_dir = META_DIR / character
    character_out_dir.mkdir(parents=True, exist_ok=True)
    character_meta_dir.mkdir(parents=True, exist_ok=True)

    csv_path = "stickers.csv"
    with open(csv_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            sticker_id = row["id"].strip()

            prompt = fill_template(template, row)
            neg_add = (row.get("negative_additions") or "").strip()
            negative = (NEGATIVE_BASE + (" " + neg_add if neg_add else "")).strip()

            wf = json.loads(json.dumps(base_workflow))  # deep copy
            set_text(wf, pos_id, prompt)
            set_text(wf, neg_id, negative)
            set_sampler_params(wf, ksampler_id, row)
            set_latent_size(wf, latent_id, row)

            # Get settings from the workflow nodes
            ksampler_node = next(n for n in wf["nodes"] if str(n["id"]) == ksampler_id)
            latent_node = next(n for n in wf["nodes"] if str(n["id"]) == latent_id)
            
            meta = {
                "id": sticker_id,
                "prompt": prompt,
                "negative_prompt": negative,
                "settings": {
                    "seed": ksampler_node["widgets_values"][0],
                    "steps": ksampler_node["widgets_values"][2],
                    "cfg": ksampler_node["widgets_values"][3],
                    "sampler": ksampler_node["widgets_values"][4],
                    "scheduler": ksampler_node["widgets_values"][5],
                    "denoise": ksampler_node["widgets_values"][6],
                    "width": latent_node["widgets_values"][0],
                    "height": latent_node["widgets_values"][1],
                },
            }
            (character_meta_dir / f"{sticker_id}.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")

            prompt_id = queue_prompt(wf)
            hist_item = wait_for_result(prompt_id)
            download_images(hist_item, sticker_id, character_out_dir)

            print(f"Saved: {sticker_id}")

if __name__ == "__main__":
    main()
