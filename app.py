import streamlit as st
import random

# ---------------------------
# Page Config
# ---------------------------
st.set_page_config(page_title="AI Generator", layout="wide")

# ---------------------------
# Title
# ---------------------------
st.title("🧠 AI Content Generator (No API Version)")
st.write("Generate Stories, Captions, Paragraphs, Ideas & More!")

# ---------------------------
# Input
# ---------------------------
prompt = st.text_input("Enter your topic:")

category = st.selectbox("Choose content type:", [
    "Story", "Caption", "Paragraph", "Motivation", "Business Idea", "College Life"
])

# ---------------------------
# Templates
# ---------------------------

story_templates = [
    "Once upon a time, {} changed everything forever.",
    "In a world where {} was everything, one person stood against it.",
    "The day {} happened, history took a new turn.",
    "{} was never supposed to exist, yet it became unstoppable.",
    "People feared {}, but one brave soul decided to explore it.",
    "The mystery of {} remained unsolved for years.",
    "Everything began with {}, and nothing was the same again."
]

caption_templates = [
    "{} vibes only ✨",
    "Living my best {} life 💫",
    "{} is the energy today 🔥",
    "Obsessed with {} 💯",
    "{} hits different 😎",
    "Just me and {} 🌸",
    "Mood: {} 💥"
]

paragraph_templates = [
    "{} is an important aspect of modern life and influences many areas.",
    "In today’s world, {} has gained significant attention and relevance.",
    "{} plays a major role in shaping future opportunities.",
    "Understanding {} can help improve decision-making and innovation.",
    "{} continues to evolve with advancements in technology.",
    "{} affects both individuals and society at large.",
    "The importance of {} cannot be ignored in today’s fast-paced world."
]

motivation_templates = [
    "No matter how hard things get, {} will make you stronger.",
    "Believe in yourself and keep pushing through {}.",
    "{} is not the end — it’s just the beginning.",
    "Success comes to those who embrace {} with courage.",
    "Let {} fuel your journey to greatness.",
    "Every challenge like {} builds your character.",
    "Rise above {} and prove your strength."
]

business_templates = [
    "A startup based on {} can solve real-world problems effectively.",
    "{} can be turned into a profitable business with the right strategy.",
    "An innovative idea involving {} could disrupt the market.",
    "Using {} in business can create unique opportunities.",
    "{} has the potential to become a successful startup.",
    "Entrepreneurs can explore {} to build scalable solutions.",
    "{} combined with technology can lead to major success."
]

college_templates = [
    "{} makes college life unforgettable.",
    "In college, {} becomes a part of daily routine.",
    "{} is what every student experiences at least once.",
    "College life is incomplete without {}.",
    "{} creates memories that last forever.",
    "From classes to fun, {} defines student life.",
    "{} is what makes college truly exciting."
]

# ---------------------------
# Generate Logic
# ---------------------------
if st.button("Generate"):
    if prompt:

        if category == "Story":
            output = random.choice(story_templates).format(prompt)

        elif category == "Caption":
            output = random.choice(caption_templates).format(prompt)

        elif category == "Paragraph":
            output = random.choice(paragraph_templates).format(prompt)

        elif category == "Motivation":
            output = random.choice(motivation_templates).format(prompt)

        elif category == "Business Idea":
            output = random.choice(business_templates).format(prompt)

        elif category == "College Life":
            output = random.choice(college_templates).format(prompt)

        st.success("✨ Generated Output:")
        st.write(output)

    else:
        st.warning("Please enter a topic!")

# ---------------------------
# Footer
# ---------------------------
st.markdown("---")
st.caption("Built using Streamlit | Generative AI Concept Project")