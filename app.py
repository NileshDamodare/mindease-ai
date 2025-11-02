import streamlit as st
from textblob import TextBlob
import openai

st.set_page_config(page_title="MindEase AI", page_icon="🧘‍♀️")

st.title("🧠 MindEase AI - Your Wellness Companion")
st.write("Talk about your day or feelings, and MindEase will respond with empathy and care.")

# Input section
user_input = st.text_area("How are you feeling today?", "")

if st.button("Send"):
    if user_input.strip() == "":
        st.warning("Please type something first.")
    else:
        # Sentiment detection
        sentiment = TextBlob(user_input).sentiment.polarity
        if sentiment > 0.1:
            mood = "Positive "
            suggestion = "Keep up the good vibes! Try journaling what made you happy today."
        elif sentiment < -0.1:
            mood = "Negative "
            suggestion = "It sounds like you're having a tough time. Take a short walk or talk to someone you trust."
        else:
            mood = "Neutral "
            suggestion = "Try a mindfulness break or deep breathing for a few minutes."

        # AI-generated empathetic reply (optional if OpenAI API key available)
        st.subheader(f"Detected Mood: {mood}")
        st.info(suggestion)

st.markdown("---")
st.caption("This prototype respects privacy — no data is stored or shared.")
