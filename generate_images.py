#!/usr/bin/env python3
import os
import csv
import base64
import time
import argparse
from datetime import datetime
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import Dict, Any
import threading

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

OUT_DIR = Path("out")
OUT_DIR.mkdir(parents=True, exist_ok=True)

API_KEY = os.getenv("OPENAI_API_KEY")
if not API_KEY:
    raise SystemExit("Missing OPENAI_API_KEY. Put it in .env or export it.")

client = OpenAI(api_key=API_KEY)

# Rate limiting: 5 images per minute
RATE_LIMIT_IMAGES = 5
RATE_LIMIT_WINDOW = 60  # seconds
rate_limit_lock = threading.Lock()
request_times = []

def save_b64_png(b64_data: str, path: Path) -> None:
    raw = base64.b64decode(b64_data)
    path.write_bytes(raw)

def normalize_size(size: str) -> str:
    # gpt-image-1 supports common square sizes; keep it simple/consistent for stickers.
    # If blank or invalid, default to 1024x1024.
    allowed = {"1024x1024", "1536x1536", "2048x2048"}
    return size if size in allowed else "1024x1024"

def wait_for_rate_limit(num_images: int) -> None:
    """Wait if necessary to respect the 5 images per minute rate limit."""
    global request_times
    
    with rate_limit_lock:
        current_time = time.time()
        
        # Remove requests older than 1 minute
        request_times = [t for t in request_times if current_time - t < RATE_LIMIT_WINDOW]
        
        # Check if we can make this request
        if len(request_times) + num_images > RATE_LIMIT_IMAGES:
            # Calculate how long to wait
            oldest_request = min(request_times) if request_times else current_time
            wait_time = RATE_LIMIT_WINDOW - (current_time - oldest_request) + 1  # +1 for safety
            
            if wait_time > 0:
                print(f"Rate limit reached. Waiting {wait_time:.1f} seconds...")
                time.sleep(wait_time)
                
                # Clean up old requests after waiting
                current_time = time.time()
                request_times = [t for t in request_times if current_time - t < RATE_LIMIT_WINDOW]
        
        # Record this request
        request_times.extend([current_time] * num_images)

def generate_single_image_set(row: Dict[str, Any], row_index: int, run_dir: Path) -> str:
    """Generate images for a single row and return status message."""
    sticker_id = (row.get("id") or "").strip() or f"sticker_{row_index+1}"
    prompt = (row.get("prompt") or "").strip()
    negative = (row.get("negative") or "").strip()
    n = int((row.get("n") or "1").strip() or "1")
    size = normalize_size((row.get("size") or "").strip())

    if not prompt:
        return f"Skipped {sticker_id}: empty prompt"

    # Combine negative prompt if provided
    final_prompt = prompt if not negative else f"{prompt}\n\nNegative prompt:\n{negative}"

    try:
        print(f"Generating {sticker_id} (n={n}, size={size})...")

        # Wait for rate limit before making API call
        wait_for_rate_limit(n)

        # Images API (gpt-image-1)
        resp = client.images.generate(
            model="gpt-image-1.5",
            prompt=final_prompt,
            size=size,
            n=n,
            output_format="png",
        )

        # Save each returned image
        for i, item in enumerate(resp.data, start=1):
            out_path = run_dir / f"{sticker_id}_{i}.png"
            save_b64_png(item.b64_json, out_path)

        return f"✓ Generated {sticker_id} ({len(resp.data)} images)"
    
    except Exception as e:
        return f"✗ Failed {sticker_id}: {str(e)}"

def main():
    parser = argparse.ArgumentParser(description="Generate images from prompts CSV")
    parser.add_argument("--character", "-c", default="slime", 
                       help="Character name (default: slime)")
    args = parser.parse_args()
    
    character = args.character
    character_dir = Path("characters") / character
    
    if not character_dir.exists():
        raise SystemExit(f"Character directory not found: {character_dir}")
    
    in_path = character_dir / "prompts.csv"
    if not in_path.exists():
        raise SystemExit(f"prompts.csv not found in {character_dir}. Create it with columns: id,prompt,negative,n,size")

    run_stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    run_dir = OUT_DIR / character / run_stamp
    run_dir.mkdir(parents=True, exist_ok=True)

    with in_path.open("r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    # Filter out rows with empty prompts
    valid_rows = [(row, i) for i, row in enumerate(rows) if (row.get("prompt") or "").strip()]
    
    if not valid_rows:
        print("No valid prompts found in CSV")
        return

    # Calculate total images to estimate time
    total_images = sum(int((row.get("n") or "1").strip() or "1") for row, _ in valid_rows)
    estimated_minutes = max(1, total_images / RATE_LIMIT_IMAGES)
    
    print(f"Processing {len(valid_rows)} image sets ({total_images} total images)")
    print(f"Estimated time: ~{estimated_minutes:.1f} minutes (due to 5 images/minute rate limit)")

    # Use single worker to respect rate limits - parallel requests would just queue up anyway
    max_workers = 1
    
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        # Submit all tasks
        future_to_row = {
            executor.submit(generate_single_image_set, row, row_index, run_dir): (row, row_index)
            for row, row_index in valid_rows
        }
        
        # Process completed tasks as they finish
        for future in as_completed(future_to_row):
            result = future.result()
            print(result)

    print(f"Done. Images saved to: {run_dir}")
    print(f"Character: {character}")

if __name__ == "__main__":
    main()
