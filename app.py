import os
import streamlit as st
from groq import Groq

# Easy settings you can change later
APP_TITLE = "My AI Helper"
MODEL = "openai/gpt-oss-20b"

st.set_page_config(page_title=APP_TITLE)
st.title(APP_TITLE)

task = st.radio(
    "Choose what you want to do:",
    ["Summarize", "Translate", "Write"],
    horizontal=True,
)

user_text = st.text_area("Type or paste your text here:", height=160)

if st.button("Go"):
    api_key = os.environ.get("GROQ_API_KEY")

    if not api_key:
        st.error("The GROQ_API_KEY is missing. Please add it in your settings and try again.")
    elif not user_text.strip():
        st.warning("Please type some text first before clicking Go.")
    else:
        prompts = {
            "Summarize": f"Summarize the following text clearly and briefly:\n\n{user_text}",
            "Translate": f"Translate the following text into clear, natural English (or into Hindi if it is already in English):\n\n{user_text}",
            "Write": f"Write a helpful, clear response based on this request:\n\n{user_text}",
        }

        try:
            client = Groq(api_key=api_key)
            response = client.chat.completions.create(
                model=MODEL,
                messages=[{"role": "user", "content": prompts[task]}],
            )
            answer = response.choices[0].message.content
            st.subheader("Answer")
            st.write(answer)
        except Exception:
            st.error("Something went wrong while talking to the AI. Please check your key or try again in a moment.")
