# Sticker Generator

A multi-character sticker generation system supporting both OpenAI and ComfyUI workflows with centralized prompt management.

## Structure

```
build_character_prompts.py   # Centralized CSV generation script
characters/
  slime/                    # Character-specific files
    prompts.csv            # Generated prompts for this character
    prompt_library.md      # Prompt documentation
    prompt_template.txt    # Template with placeholders
    build_prompts_csv.py   # Character config (DEFAULT_NEGATIVE, STYLES, REQUIRED_KEYS)
  scoot-the-cat/           # Another character
    prompts.csv
    prompt_library.md
    prompt_template.txt
    build_prompts_csv.py
out/
  slime/                   # Character-specific output
    20241214-090000/       # Timestamped runs
comfy/                     # ComfyUI workflow files
    meta/                  # Metadata storage
```

## Usage

### Generate Prompts CSV

**Generate for all characters (recommended):**
```bash
python build_character_prompts.py
```

**Generate for specific character:**
```bash
python build_character_prompts.py slime
python build_character_prompts.py scoot-the-cat
```

### Generate Images with OpenAI
```bash
# Default character (slime)
python generate_images.py

# Specific character
python generate_images.py --character slime
python generate_images.py -c slime
```

### Generate Images with ComfyUI
```bash
cd comfy
python generate_comfy_batch.py --character slime
```

## Adding New Characters

1. Create a new directory: `characters/<character-name>/`
2. Add your `prompt_template.txt` file
3. Create `build_prompts_csv.py` with this minimal structure:

```python
#!/usr/bin/env python3
"""
Character-specific configuration for <Character Name>.
This file contains only the DEFAULT_NEGATIVE and STYLES specific to this character.
Use the centralized build_character_prompts.py script to generate the CSV.
"""

# Put your negative prompt here once; it will be copied into every row.
DEFAULT_NEGATIVE = (
    "Your character-specific negative prompts here..."
)

# Required keys for template replacement validation
REQUIRED_KEYS = ["KEY1", "KEY2", "KEY3"]  # Adjust based on your template

# Each entry becomes one CSV row.
STYLES = [
    {
        "id": "unique_style_id",
        "replacements": {
            "KEY1": "value1",
            "KEY2": "value2",
            "KEY3": "value3",
        },
    },
    # Add more styles...
]
```

4. Run `python build_character_prompts.py` to generate CSVs for all characters

## Character System Benefits

- **No code duplication** - All CSV generation logic is centralized
- **Easy maintenance** - Update the core logic in one place
- **Simple character addition** - New characters only need configuration, not implementation
- **Consistent output** - All characters use the same generation process

Output will be organized in `out/<character-name>/` automatically.