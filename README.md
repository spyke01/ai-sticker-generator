# Sticker Generator

A multi-character sticker generation system supporting both OpenAI and ComfyUI workflows.

## Structure

```
characters/
  slime/                    # Character-specific files
    prompts.csv            # Generated prompts for this character
    prompt_library.md      # Prompt documentation
    prompt_template.txt    # Template with placeholders
    build_prompts_csv.py   # Script to generate prompts.csv
out/
  slime/                   # Character-specific output
    20241214-090000/       # Timestamped runs
comfy/                     # ComfyUI workflow files
    meta/                  # Metadata storage
```

## Usage

### Generate Prompts CSV
```bash
cd characters/slime
python build_prompts_csv.py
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

1. Create a new character directory: `characters/new_character/`
2. Copy template files from `characters/slime/`
3. Customize the prompts and templates for your character
4. Run the generation scripts with `--character new_character`

Output will be organized in `out/new_character/` automatically.