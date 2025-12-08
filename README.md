[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/zrsH8x_3)

# 🎨 AI Image Generator

An intelligent image generation web application powered by HuggingFace's FLUX.1-schnell model. Transform your text descriptions into stunning AI-generated images using a beautiful Streamlit interface.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.50+-red.svg)
![HuggingFace](https://img.shields.io/badge/HuggingFace-API-yellow.svg)

## ✨ Features

- 🎨 **Text-to-Image Generation**: Convert text prompts into high-quality images
- 🚀 **Fast Processing**: Uses FLUX.1-schnell model optimized for speed
- 💡 **Example Prompts**: Built-in inspiration for creative ideas
- ⬇️ **Download Images**: Save your generated images as PNG files
- 🎯 **Clean UI**: Beautiful, user-friendly interface with gradient designs
- ⚡ **Real-time Feedback**: Loading indicators and error handling
- 🔒 **Secure**: API keys stored in environment variables

## 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| **Python** | Core programming language |
| **Streamlit** | Web application framework |
| **HuggingFace Hub** | AI model inference API |
| **FLUX.1-schnell** | Fast, high-quality image generation model |
| **Pillow (PIL)** | Image processing |
| **python-dotenv** | Environment variable management |

## 📋 Prerequisites

- Python 3.8 or higher
- HuggingFace account (free)
- HuggingFace API token with **Write** permissions

## 🚀 Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/CodeCubCA/ai-image-generator-rowan-codecub.git
cd ai-image-generator-rowan-codecub
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Get Your HuggingFace API Token

1. Go to [HuggingFace Settings - Tokens](https://huggingface.co/settings/tokens)
2. Click **"Create new token"**
3. Give it a name (e.g., "AI Image Generator")
4. Select **"Write"** permissions (or at minimum "Make calls to the serverless Inference API")
5. Click **"Generate token"**
6. Copy the token (it starts with `hf_`)

⚠️ **Important**: Read-only tokens will NOT work for the Inference API!

### 4. Configure Environment Variables

1. Copy the example environment file:
   ```bash
   cp .env.example .env
   ```

2. Open `.env` and add your token:
   ```
   HUGGINGFACE_TOKEN=hf_your_actual_token_here
   ```

### 5. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser at `http://localhost:8501`

## 💻 Usage

1. **Enter a Prompt**: Describe the image you want to generate in the text area
2. **Click Generate**: Press the "Generate Image" button
3. **Wait**: Image generation takes 10-30 seconds
4. **View & Download**: See your generated image and download it if you like it!

### Example Prompts

- "A serene mountain landscape at sunset with a calm lake reflection"
- "A futuristic city with flying cars and neon lights at night"
- "A cute robot playing with a kitten in a cozy living room"
- "A magical forest with glowing mushrooms and fireflies"
- "An underwater coral reef scene with colorful fish"

## 🎯 How It Works

1. **User Input**: You provide a text description of the image you want
2. **API Request**: The app sends your prompt to HuggingFace's Inference API
3. **AI Generation**: The FLUX.1-schnell model processes your request
4. **Image Display**: The generated image is displayed in the interface
5. **Download Option**: You can save the image to your device

## 📁 Project Structure

```
ai-image-generator/
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variable template
├── .gitignore            # Git ignore rules
└── README.md             # Project documentation
```

## 🔧 Troubleshooting

### "Authentication Error: Invalid or missing API token"
- Make sure your `.env` file exists and contains your token
- Verify your token has **Write** permissions (not Read-only)
- Check that the token starts with `hf_`

### "Rate Limit Exceeded"
- Free tier has limited requests per hour
- Wait a few minutes before trying again
- Consider upgrading your HuggingFace plan for more requests

### "Model Error: The AI model is unavailable"
- The model might be loading (cold start)
- Wait 1-2 minutes and try again
- Check HuggingFace status page for any outages

## 🌟 Model Information

**FLUX.1-schnell** by Black Forest Labs
- Optimized for fast generation (schnell = fast in German)
- High-quality, diverse outputs
- Wide range of artistic styles
- Publicly accessible on HuggingFace

## 🔐 Security Notes

- Never commit your `.env` file to Git (it's in `.gitignore`)
- Keep your API token private
- Don't share your token in screenshots or code
- Rotate your token if it's ever exposed

## 📝 Dependencies

```
streamlit>=1.50.0       # Web framework
python-dotenv>=1.0.0    # Environment variables
Pillow>=10.0.0          # Image processing
huggingface_hub>=0.20.0 # HuggingFace API client
```

## 🤝 Contributing

This is a student project for CodeCub's AI with Python course. Feel free to suggest improvements!

## 📄 License

This project is created for educational purposes as part of the CodeCub curriculum.

## 👨‍💻 Author

**Rowan** - Student at CodeCub

---

Made with ❤️ using Python and Streamlit
