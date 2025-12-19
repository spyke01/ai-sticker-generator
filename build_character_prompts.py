#!/usr/bin/env python3
"""
Centralized prompt CSV generator for characters.
Usage: 
  python build_character_prompts.py                    # Generate for all characters
  python build_character_prompts.py <character_name>   # Generate for specific character
Examples:
  python build_character_prompts.py
  python build_character_prompts.py scoot-the-cat
"""
import csv
import sys
from pathlib import Path
from datetime import datetime
import importlib.util


def load_character_config(character_name: str):
    """Load character-specific configuration from their build_prompts_csv.py file."""
    character_path = Path("characters") / character_name
    config_file = character_path / "build_prompts_csv.py"
    
    if not config_file.exists():
        raise SystemExit(f"Character config not found: {config_file}")
    
    # Load the module dynamically
    spec = importlib.util.spec_from_file_location("character_config", config_file)
    config_module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(config_module)
    
    # Check if this is the new flexible format (has CATS array)
    if hasattr(config_module, 'CATS'):
        return load_flexible_config(config_module)
    else:
        # Legacy format
        try:
            return {
                'DEFAULT_NEGATIVE': config_module.DEFAULT_NEGATIVE,
                'STYLES': config_module.STYLES,
                'REQUIRED_KEYS': getattr(config_module, 'REQUIRED_KEYS', []),
                'format': 'legacy'
            }
        except AttributeError as e:
            raise SystemExit(f"Missing required configuration in {config_file}: {e}")


def load_flexible_config(config_module):
    """Load configuration for the new flexible format with CATS array."""
    try:
        cats = config_module.CATS
        base_styles = getattr(config_module, 'BASE_STYLES', [])
        extra_styles = getattr(config_module, 'EXTRA_STYLES', [])
        required_keys = getattr(config_module, 'REQUIRED_KEYS', [])
        
        # Combine all styles
        all_styles = []
        
        # For each cat, create style variations
        for cat in cats:
            cat_id = cat['id']
            cat_replacements = cat['replacements']
            
            # Add base styles for this cat
            for style in base_styles:
                style_copy = {
                    'id': f"{cat_id}_{style['id']}",
                    'replacements': {**cat_replacements, **style['replacements']}
                }
                all_styles.append(style_copy)
            
            # Add extra styles for this cat
            for style in extra_styles:
                style_copy = {
                    'id': f"{cat_id}_{style['id']}",
                    'replacements': {**cat_replacements, **style['replacements']}
                }
                all_styles.append(style_copy)
            
            # Check for cat-specific snippet arrays (like APOLLO_POSE_SNIPPETS, ARTEMIS_TALKY_SNIPPETS, ARES_WOBBLY_SNIPPETS)
            for attr_name in dir(config_module):
                if attr_name.endswith('_SNIPPETS') and attr_name.startswith(cat_id.upper()):
                    snippets = getattr(config_module, attr_name)
                    for snippet in snippets:
                        snippet_copy = {
                            'id': f"{cat_id}_{snippet['id']}",
                            'replacements': {**cat_replacements, **snippet['replacements']}
                        }
                        all_styles.append(snippet_copy)
        
        return {
            'DEFAULT_NEGATIVE': config_module.DEFAULT_NEGATIVE,
            'STYLES': all_styles,
            'REQUIRED_KEYS': required_keys,
            'format': 'flexible'
        }
        
    except AttributeError as e:
        raise SystemExit(f"Missing required configuration for flexible format: {e}")


def read_template(character_path: Path) -> str:
    """Read the prompt template for a character."""
    template_path = character_path / "prompt_template.txt"
    if not template_path.exists():
        raise SystemExit(f"Missing {template_path}. Create it and paste your prompt template inside.")
    text = template_path.read_text(encoding="utf-8")
    if not text.strip():
        raise SystemExit(f"{template_path} is empty.")
    return text


def apply_replacements(template: str, repl: dict, required_keys: list) -> str:
    """Apply replacements to template with validation."""
    # Validate keys
    missing = [k for k in required_keys if k not in repl or not str(repl[k]).strip()]
    if missing:
        raise ValueError(f"Missing replacement(s): {', '.join(missing)}")

    out = template
    for key, val in repl.items():
        out = out.replace(f"[{key}]", str(val).strip())
    return out


def generate_character_csv(character_name: str) -> bool:
    """Generate CSV for a single character. Returns True on success, False on failure."""
    try:
        character_path = Path("characters") / character_name
        
        if not character_path.exists():
            print(f"    ✗ Character directory not found: {character_path}")
            return False
        
        # Load character configuration
        config = load_character_config(character_name)
        
        # Read template
        template = read_template(character_path)
        
        # Safety: ensure placeholders exist in template
        for k in config['REQUIRED_KEYS']:
            token = f"[{k}]"
            if token not in template:
                print(f"    ✗ Template missing placeholder {token}")
                return False
        
        # Generate CSV
        out_path = character_path / "prompts.csv"
        
        # Sort styles by ID in alphabetical order
        sorted_styles = sorted(config['STYLES'], key=lambda x: x["id"])
        
        with out_path.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["id", "prompt", "negative", "n", "size"], quoting=csv.QUOTE_ALL)
            writer.writeheader()

            for item in sorted_styles:
                sid = item["id"]
                prompt = apply_replacements(template, item["replacements"], config['REQUIRED_KEYS'])
                writer.writerow(
                    {
                        "id": sid,
                        "prompt": prompt.strip(),
                        "negative": config['DEFAULT_NEGATIVE'],
                        "n": 1,  # Default value
                        "size": "1024x1024",  # Default value
                    }
                )

        print(f"    ✓ Generated CSV for {character_name}")
        return True
        
    except Exception as e:
        print(f"    ✗ Failed to generate CSV for {character_name}: {e}")
        return False


def generate_all_characters():
    """Generate CSVs for all characters."""
    characters_dir = Path("characters")
    
    if not characters_dir.exists():
        print("No characters directory found.")
        return
    
    character_dirs = [d for d in characters_dir.iterdir() if d.is_dir()]
    
    if not character_dirs:
        print("No character directories found.")
        return
    
    print(f"Found {len(character_dirs)} character(s):")
    
    success_count = 0
    for char_dir in character_dirs:
        character_name = char_dir.name
        print(f"  - {character_name}")
        
        if generate_character_csv(character_name):
            success_count += 1
    
    print(f"\nGenerated CSVs for {success_count}/{len(character_dirs)} character(s).")


def main():
    if len(sys.argv) == 1:
        # No arguments - generate for all characters
        generate_all_characters()
    elif len(sys.argv) == 2:
        # One argument - generate for specific character
        character_name = sys.argv[1]
        print(f"Generating CSV for character: {character_name}")
        if generate_character_csv(character_name):
            print("Done!")
        else:
            sys.exit(1)
    else:
        print("Usage:")
        print("  python build_character_prompts.py                    # Generate for all characters")
        print("  python build_character_prompts.py <character_name>   # Generate for specific character")
        sys.exit(1)


if __name__ == "__main__":
    main()