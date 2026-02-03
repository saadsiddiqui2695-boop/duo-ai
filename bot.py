import streamlit as st
from openai import OpenAI
import random

# --- APP CONFIG ---
st.set_page_config(page_title="DuoEnglish AI", page_icon="🦉", layout="centered")

# Custom CSS for Duolingo-like feel (Green theme)
st.markdown("""
    <style>
    .stProgress > div > div > div > div { background-color: #58cc02; }
    .stButton>button { background-color: #1cb0f6; color: white; border-bottom: 4px solid #1899d6; border-radius: 12px; font-weight: bold; }
    .stButton>button:hover { background-color: #1cb0f6; color: white; }
    </style>
    """, unsafe_allow_html=True)

# API Setup
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=st.secrets["OPENROUTER_API_KEY"]
)

# --- SESSION STATE (Points & Progress) ---
if 'xp' not in st.session_state: st.session_state.xp = 0
if 'streak' not in st.session_state: st.session_state.streak = 1

# --- HEADER ---
col1, col2 = st.columns([1, 4])
with col1:
    st.image("https://cdn-icons-png.flaticon.com/512/2814/2814631.png", width=80) # Owl Icon
with col2:
    st.title("DuoEnglish AI")
    st.write(f"🔥 Streak: {st.session_state.streak} Days | ⭐ XP: {st.session_state.xp}")

# Progress Bar
st.progress(min(st.session_state.xp / 500, 1.0))

# --- APP MODULES ---
tabs = st.tabs(["🎮 Play & Learn", "📖 Grammar", "💬 Chat Practice"])

with tabs[0]:
    st.header("Daily Challenge")
    st.info("Translate this to English: 'Main roz school jata hoon'")
    
    user_ans = st.text_input("Aapka jawab:", key="ans_1")
    if st.button("Check Answer"):
        if "i go to school daily" in user_ans.lower() or "i go to school every day" in user_ans.lower():
            st.success("Sahi jawab! +20 XP 🥳")
            st.session_state.xp += 20
        else:
            st.error("Thodi galti hai! Sahi jawab: 'I go to school daily'.")

with tabs[1]:
    st.header("Grammar Shortcuts")
    topic = st.selectbox("Topic", ["Use of 'Is/Am/Are'", "Tenses (Simple Present)", "Articles (A/An/The)"])
    
    if st.button("Explain like I'm 5"):
        prompt = f"Explain the English grammar topic '{topic}' in very simple Hinglish with 3 examples. Use zero-level language."
        resp = client.chat.completions.create(
            model="stepfun/step-3.5-flash:free",
            messages=[{"role": "user", "content": prompt}]
        )
        st.markdown(resp.choices[0].message.content)

with tabs[2]:
    st.header("Conversation Practice")
    scenario = st.selectbox("Scenario", ["At a Restaurant", "Job Interview", "Introducing Yourself"])
    
    if st.button("Start Chat"):
        st.write(f"AI: Hello! Let's practice '{scenario}'. I will start.")
        # AI Chat logic here (previous code chat logic)