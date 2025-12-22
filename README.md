# AI Image Generator 🎨

A web application that transforms text descriptions into stunning AI-generated images using the FLUX.1-schnell model from HuggingFace.

## Features

- **Text-to-Image Generation**: Convert your text descriptions into high-quality images
- **10 Style Presets**: Choose from various artistic styles including:
  - Realistic (photorealistic, 8K photography)
  - Anime (manga, vibrant colors)
  - Digital Art (concept art, artstation trending)
  - Watercolor (soft colors, artistic)
  - Oil Painting (classical art style)
  - Cyberpunk (neon, futuristic)
  - Fantasy (magical, epic)
  - Minimalist (clean, modern)
  - 3D Render (octane render)
  - Sketch (hand drawn, linework)
- **Compact UI**: Clean, user-friendly interface optimized for quick generation
- **Download Images**: Save your generated images as PNG files
- **Session State**: View your last generated image and prompt

## Technologies Used

- **Python 3.8+**
- **Streamlit** - Web framework for the UI
- **HuggingFace Inference API** - AI model inference
- **FLUX.1-schnell** - Fast, high-quality image generation model
- **Pillow (PIL)** - Image processing
- **python-dotenv** - Environment variable management

## Installation

1. Clone the repository:
```bash
git clone https://github.com/CodeCubCA/ai-image-generator.git
cd ai-image-generator
```

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

3. Set up your HuggingFace API token:
   - Go to [HuggingFace Settings](https://huggingface.co/settings/tokens)
   - Create a new token with **Write** permissions
   - Create a `.env` file in the project root:
   ```
   HUGGINGFACE_TOKEN=your_token_here
   ```

## How to Run Locally

1. Start the Streamlit app:
```bash
streamlit run app.py
```

2. Open your browser and navigate to:
```
http://localhost:8501
```

3. Enter your image description, choose a style, and click "Generate Image"!

## Usage

1. **Describe Your Image**: Enter a detailed text description of the image you want to generate
2. **Choose a Style**: Select from 10 different artistic style presets
3. **Generate**: Click the generate button and wait 10-30 seconds
4. **Download**: Save your generated image to your device

## Example Prompts

- "A serene mountain landscape at sunset"
- "A magical forest with glowing mushrooms"
- "A futuristic city with flying cars"
- "A steampunk airship in the clouds"
- "A cute robot playing with a kitten"

## Live Demo

Check out the live version on HuggingFace Spaces:
[https://huggingface.co/spaces/rowan-codecub/ai_image_generator](https://huggingface.co/spaces/rowan-codecub/ai_image_generator)

## License

MIT License - feel free to use this project for learning and development!

## Credits

Powered by HuggingFace 🤗 and the FLUX.1-schnell model by Black Forest Labs
