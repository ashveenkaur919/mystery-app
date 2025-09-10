# app.py — Mystery Story Generator App (Gemini API + Streamlit)

import streamlit as st
import google.generativeai as genai
import os

# ---------------- SETUP ----------------
# ⚠️ Your API key goes here
genai.configure(api_key="AIzaSyCQYvxKPikT7KvVHDVpLlYvAF6PNrQcUX4")

# Load Gemini model
model = genai.GenerativeModel("gemini-1.5-flash")

# ---------------- HELPER ----------------
def generate_story(detective, crime, suspects, clues, style, twist, words):
    prompt = f"""
    Write a detective mystery story of about {words} words.
    Detective: {detective}
    Crime: {crime}
    Suspects: {suspects}
    Clues: {clues}
    Style/Tone: {style}
    Include a twist culprit: {twist}.
    Make it engaging with dialogues, dramatic narration, and a clear ending.
    """
    try:
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        return f"❌ Gemini request failed: {e}"

# ---------------- UI ----------------
st.set_page_config(page_title="Mystery Story Generator App", page_icon="🕵️", layout="centered")

st.title("🕵️ Mystery Story Generator App")
st.caption("An AI tool that creates short detective stories with user-chosen elements.")

with st.sidebar:
    st.header("Your Inputs")
    style = st.selectbox("Style / Tone", ["Noir", "Cozy", "Procedural"])
    detective = st.text_input("Detective Name", "Jack Carter")
    crime = st.text_input("Crime / Mystery", "Diamond stolen during a gala")
    suspects = st.text_input("Suspects (comma-separated)", "Emma Lewis, Marcus Reed, Victor Alvarez")
    clues = st.text_input("Clues (comma-separated)", "broken display case, glove with glass dust")
    words = st.slider("Target length (words)", 200, 1200, 400, 50)
    twist = st.checkbox("Include twist culprit", value=True)

col1, col2 = st.columns(2)
with col1:
    gen = st.button("🎯 Generate Story", type="primary")
with col2:
    regen = st.button("🔄 Regenerate (new take)")

st.subheader("📖 Your Mystery Story")

# ---------------- RUN ----------------
if gen or regen:
    story = generate_story(detective, crime, suspects, clues, style, twist, words)
    st.write(story)

