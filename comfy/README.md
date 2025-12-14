# ComfyUI Batch Sticker Generator

A Python tool for generating batches of AI-generated sticker illustrations using ComfyUI. This project creates consistent slime character stickers with customizable internal elements, emotions, and poses based on CSV input data.

## Features

- Batch generation of sticker illustrations from CSV data
- Template-based prompt system with variable substitution
- Integration with ComfyUI API for AI image generation
- Automatic metadata generation and storage
- Configurable sampling parameters (seed, steps, CFG, etc.)
- Support for custom negative prompts and additions

## Prerequisites

- Python 3.7+
- ComfyUI running locally or accessible via network
- SDXL model loaded in ComfyUI (`sd_xl_base_1.0.safetensors` by default)

## Setup

### 1. Clone or Download the Project

```bash
git clone <your-repo-url>
cd comfy-batch-generator
```

### 2. Create Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate Virtual Environment

**On macOS/Linux:**
```bash
source .venv/bin/activate
```

**On Windows:**
```bash
.venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Set Up ComfyUI

1. Ensure ComfyUI is running and accessible
2. Load the SDXL base model (`sd_xl_base_1.0.safetensors`)
3. Verify the API is accessible at `http://127.0.0.1:8000` (default)

## Configuration

### Environment Variables

- `COMFY_URL`: ComfyUI API endpoint (default: `http://127.0.0.1:8000`)

```bash
export COMFY_URL="http://your-comfy-server:8000"
```

### Required Files

The project expects these files in the root directory:

- `stickers.csv` - Input data for batch generation
- `prompt_template.txt` - Base prompt template with placeholders
- `workflow_api.json` - ComfyUI workflow configuration
- `prompt_library.md` - Reference guide for prompt components

## Usage

### 1. Prepare Your Data

Edit `stickers.csv` with your sticker specifications:

```csv
id,internal_primary,internal_secondary,mouth_style,emotional_state,pose_prop_context,negative_additions,seed,num_images
airplane_nap_001,"a small carry-on suitcase","air bubbles only","none","drained and low energy","sleeping on an airplane seat wearing a simple dark eye mask","",123,1
```

**CSV Columns:**
- `id`: Unique identifier for the sticker
- `internal_primary`: Main internal element (compass, suitcase, etc.)
- `internal_secondary`: Optional secondary element
- `mouth_style`: Mouth expression style
- `emotional_state`: Character's emotional tone
- `pose_prop_context`: Pose and environmental context
- `negative_additions`: Additional negative prompt terms
- `seed`: Random seed (optional, auto-generated if empty)
- `num_images`: Number of images to generate

### 2. Customize the Prompt Template

Modify `prompt_template.txt` to adjust the base prompt. The template uses these placeholders:

- `[INTERNAL_PRIMARY]` - Primary internal element
- `[INTERNAL_SECONDARY]` - Secondary internal element  
- `[MOUTH_STYLE]` - Mouth expression
- `[EMOTIONAL_STATE]` - Emotional state
- `[POSE_PROP_CONTEXT]` - Pose and context

### 3. Run the Generator

```bash
python generate_comfy_batch.py
```

### 4. Check Output

Generated files will be saved to:

- `out/` - Generated images (`{sticker_id}_{number}.png`)
- `meta/` - Metadata JSON files (`{sticker_id}.json`)

## Project Structure

```
.
├── .venv/                    # Virtual environment
├── generate_comfy_batch.py   # Main generation script
├── stickers.csv             # Input data
├── prompt_template.txt      # Prompt template
├── prompt_library.md        # Reference guide
├── workflow_api.json        # ComfyUI workflow
├── out/                     # Generated images (created automatically)
└── meta/                    # Metadata files (created automatically)
```

## Workflow Configuration

The `workflow_api.json` file defines the ComfyUI node graph. The script expects:

- Two `CLIPTextEncode` nodes (positive and negative prompts)
- One `KSampler` node for generation parameters
- One `EmptyLatentImage` node for image dimensions
- One `SaveImage` node for output

## Customization

### Adding New Parameters

To add new CSV columns and template variables:

1. Add the column to `stickers.csv`
2. Add the placeholder to `prompt_template.txt`
3. Update the `fill_template()` function in `generate_comfy_batch.py`

### Modifying Generation Settings

Default settings can be changed in the CSV or by modifying the default values in:

- `set_sampler_params()` - Sampling parameters
- `set_latent_size()` - Image dimensions

## Troubleshooting

### Common Issues

1. **Connection Error**: Ensure ComfyUI is running and accessible
2. **Missing Model**: Load the required SDXL model in ComfyUI
3. **Workflow Errors**: Verify `workflow_api.json` matches your ComfyUI setup
4. **No Images Generated**: Check that workflow ends with a `SaveImage` node

### Debug Mode

Add print statements or logging to track generation progress:

```python
print(f"Processing: {sticker_id}")
print(f"Prompt ID: {prompt_id}")
```

## License

[Add your license information here]

## Contributing

[Add contribution guidelines here]