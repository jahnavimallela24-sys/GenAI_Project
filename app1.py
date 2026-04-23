import streamlit as st
from transformers import pipeline
import torch
from diffusers import StableDiffusionPipeline

# ---------------------------
# Page Config
# ---------------------------
st.set_page_config(
    page_title="AI Content Generator",
    layout="wide"
)

# ---------------------------
# Custom CSS
# ---------------------------
st.markdown("""
<style>
.main {
    background-color: #0e1117;
    color: white;
}
.stButton>button {
    background-color: #4CAF50;
    color: white;
    border-radius: 10px;
    height: 3em;
    width: 100%;
}
</style>
""", unsafe_allow_html=True)

# ---------------------------
# Title
# ---------------------------
st.title(" AI Content Generator")
st.write("Generate Text and Images using Generative AI")

# ---------------------------
# Load Models (Caching)
# ---------------------------
@st.cache_resource
def load_text_model():
    return pipeline("text-generation", model="gpt2")

@st.cache_resource
def load_image_model():
    return StableDiffusionPipeline.from_pretrained(
        "runwayml/stable-diffusion-v1-5"
    ).to("cpu")

text_generator = load_text_model()

# ---------------------------
# Tabs
# ---------------------------
tab1, tab2 = st.tabs([" Text Generator", " Image Generator"])

# ===========================
# TEXT GENERATION TAB
# ===========================
with tab1:
    st.subheader("Generate Text")

    prompt = st.text_area("Enter your prompt:", height=150)

    col1, col2 = st.columns(2)

    with col1:
        max_length = st.slider("Max Length", 50, 300, 120)

    with col2:
        temperature = st.slider("Creativity (Temperature)", 0.1, 1.5, 0.7)

    if st.button("Generate Text"):
        if prompt:
            with st.spinner("Generating..."):
                result = text_generator(
                    prompt,
                    max_length=max_length,
                    temperature=temperature,
                    num_return_sequences=1
                )

                st.success("Generated Text:")
                st.write(result[0]['generated_text'])
        else:
            st.warning("Please enter a prompt!")

# ===========================
# IMAGE GENERATION TAB
# ===========================
with tab2:
    st.subheader("Generate Image")

    img_prompt = st.text_input("Enter image prompt:")

    if st.button("Generate Image"):
        if img_prompt:
            with st.spinner("Loading model & generating image..."):
                pipe = load_image_model()

                image = pipe(img_prompt).images[0]

                st.image(image, caption="Generated Image", use_column_width=True)
        else:
            st.warning("Please enter a prompt!")