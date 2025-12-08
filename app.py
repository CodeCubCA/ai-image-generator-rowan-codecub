import streamlit as st
from huggingface_hub import InferenceClient
from PIL import Image
import os
from dotenv import load_dotenv
import io

# Load environment variables
load_dotenv()

# Configuration
HUGGINGFACE_TOKEN = os.getenv("HUGGINGFACE_TOKEN")
MODEL_NAME = "black-forest-labs/FLUX.1-schnell"

# Page configuration
st.set_page_config(
    page_title="AI Image Generator",
    page_icon="🎨",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Custom CSS for compact UI
st.markdown("""
    <style>
    /* Compact layout */
    .main {
        padding: 1rem 2rem;
        max-width: 900px;
    }
    .block-container {
        padding-top: 1rem;
        padding-bottom: 1rem;
    }
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    /* Compact button */
    .stButton>button {
        width: 100%;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        font-weight: 600;
        padding: 0.6rem;
        border-radius: 8px;
        border: none;
        font-size: 1rem;
        margin-top: 0.5rem;
    }
    .stButton>button:hover {
        background: linear-gradient(135deg, #764ba2 0%, #667eea 100%);
        box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4);
    }
    /* Compact title */
    .title {
        text-align: center;
        color: #667eea;
        font-size: 2rem;
        font-weight: 700;
        margin-bottom: 0.3rem;
    }
    .subtitle {
        text-align: center;
        color: #666;
        font-size: 0.95rem;
        margin-bottom: 1rem;
    }
    /* Compact text area */
    .stTextArea textarea {
        min-height: 60px !important;
        max-height: 150px !important;
    }
    /* Compact expander */
    .streamlit-expanderHeader {
        font-size: 0.9rem;
        padding: 0.5rem;
    }
    /* Info box */
    .info-box {
        background: #f0f2f6;
        padding: 0.8rem;
        border-radius: 8px;
        margin: 0.5rem 0;
        border-left: 4px solid #667eea;
        font-size: 0.9rem;
    }
    .hint {
        text-align: center;
        color: #888;
        font-size: 0.85rem;
        margin-top: 0.3rem;
    }
    </style>

""", unsafe_allow_html=True)

# Header
st.markdown('<h1 class="title">🎨 AI Image Generator</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Transform your words into stunning images using AI</p>', unsafe_allow_html=True)

# Check if API token is configured
if not HUGGINGFACE_TOKEN:
    st.error("⚠️ HuggingFace API token not found!")
    st.markdown("""
        <div class="info-box">
        <h3>Setup Instructions:</h3>
        <ol>
            <li>Go to <a href="https://huggingface.co/settings/tokens" target="_blank">HuggingFace Settings</a></li>
            <li>Create a new token with <b>Write</b> permissions</li>
            <li>Copy the token and add it to your <code>.env</code> file as:<br>
                <code>HUGGINGFACE_TOKEN=your_token_here</code></li>
            <li>Restart the application</li>
        </ol>
        </div>
    """, unsafe_allow_html=True)
    st.stop()

# Initialize session state
if 'generated_image' not in st.session_state:
    st.session_state.generated_image = None
if 'last_prompt' not in st.session_state:
    st.session_state.last_prompt = ""
if 'last_style' not in st.session_state:
    st.session_state.last_style = "None"

# Main content
st.markdown("### 💭 Describe your image")

# Example prompts
with st.expander("✨ Need inspiration?"):
    st.markdown("""
    - A serene mountain landscape at sunset • A magical forest with glowing mushrooms
    - A futuristic city with flying cars • A steampunk airship in the clouds
    - A cute robot playing with a kitten • A cozy coffee shop on a rainy day
    """)

# Prompt input
prompt = st.text_area(
    "Enter your image description:",
    height=80,
    placeholder="E.g., A beautiful sunset over a calm ocean with dolphins jumping...",
    label_visibility="collapsed"
)

# Style Chooser
st.markdown("### 🎨 Choose a Style")
style_options = {
    "None": "",
    "Realistic": "photorealistic, highly detailed, 8k, professional photography",
    "Anime": "anime style, manga, vibrant colors, detailed",
    "Oil Painting": "oil painting, classical art style, textured brush strokes",
    "Digital Art": "digital art, concept art, artstation trending",
    "Watercolor": "watercolor painting, soft colors, artistic",
    "Cyberpunk": "cyberpunk style, neon lights, futuristic, dystopian",
    "Fantasy": "fantasy art, magical, epic, detailed illustration",
    "Minimalist": "minimalist art, simple, clean lines, modern",
    "3D Render": "3D render, octane render, high quality, detailed",
    "Sketch": "pencil sketch, hand drawn, artistic, detailed linework"
}

selected_style = st.selectbox(
    "Style",
    options=list(style_options.keys()),
    label_visibility="collapsed"
)

# Advanced options (optional)
with st.expander("⚙️ Model Info"):
    st.markdown(f"**Model:** {MODEL_NAME} - Fast generation, high-quality outputs")

# Generate button
if st.button("🎨 Generate Image"):
    if not prompt.strip():
        st.warning("⚠️ Please enter a description for your image!")
    else:
        try:
            # Show loading state
            with st.spinner("🎨 Creating your masterpiece... This may take 10-30 seconds..."):
                # Initialize HuggingFace client
                client = InferenceClient(token=HUGGINGFACE_TOKEN)

                # Combine prompt with style
                style_suffix = style_options[selected_style]
                full_prompt = f"{prompt}, {style_suffix}" if style_suffix else prompt

                # Generate image
                image = client.text_to_image(
                    prompt=full_prompt,
                    model=MODEL_NAME
                )

                # Store in session state
                st.session_state.generated_image = image
                st.session_state.last_prompt = prompt
                st.session_state.last_style = selected_style

            st.success("✅ Image generated successfully!")

        except Exception as e:
            error_message = str(e)

            # Handle specific errors
            if "401" in error_message or "unauthorized" in error_message.lower():
                st.error("🔑 Authentication Error: Invalid or missing API token.")
                st.info("Please check that your HUGGINGFACE_TOKEN in .env file is correct and has Write permissions.")
            elif "rate limit" in error_message.lower() or "429" in error_message:
                st.error("⏳ Rate Limit Exceeded: You've made too many requests.")
                st.info("Free tier has limited requests. Please wait a few minutes and try again.")
            elif "model" in error_message.lower() or "not found" in error_message.lower():
                st.error("🤖 Model Error: The AI model is unavailable.")
                st.info("The model might be loading or temporarily unavailable. Try again in a moment.")
            else:
                st.error(f"❌ Error generating image: {error_message}")
                st.info("Please try again or try a different prompt.")

# Display generated image
if st.session_state.generated_image:
    st.markdown("---")
    st.markdown("### 🖼️ Result")
    style_badge = f" • **Style:** {st.session_state.last_style}" if st.session_state.last_style != "None" else ""
    st.markdown(f"*{st.session_state.last_prompt}*{style_badge}")

    # Display the image
    st.image(
        st.session_state.generated_image,
        use_container_width=True
    )

    # Download button
    img_bytes = io.BytesIO()
    st.session_state.generated_image.save(img_bytes, format='PNG')
    img_bytes.seek(0)

    st.download_button(
        label="⬇️ Download Image",
        data=img_bytes,
        file_name=f"ai_generated_{st.session_state.last_prompt[:30].replace(' ', '_')}.png",
        mime="image/png"
    )

# Footer
st.markdown('<div style="text-align: center; color: #888; font-size: 0.8rem; margin-top: 1rem;">Powered by HuggingFace 🤗 FLUX.1-schnell</div>', unsafe_allow_html=True)
