"""
Fitness Goal Selector – Enhanced UI Version
-----------------------------------------
This version improves:
• UI look & feel
• Card-style layout
• Icons & emojis
• Clear structure for demo / reel / final-year project

Run with:
python -m streamlit run app.py
"""

try:
    import streamlit as st
except ModuleNotFoundError:
    raise ModuleNotFoundError("Install Streamlit using: python -m pip install streamlit")

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Fitness Goal Selector",
    page_icon="🏋️",
    layout="centered"
)

# ---------------- CUSTOM STYLE ----------------
st.markdown(
    """
    <style>
    .card {
        padding: 20px;
        border-radius: 15px;
        background-color: #f9f9f9;
        box-shadow: 0px 4px 10px rgba(0,0,0,0.1);
        margin-bottom: 20px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# ---------------- HEADER ----------------
st.markdown("<h1 style='text-align:center;'>🏋️ Fitness Goal Selector</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;'>Get a quick workout suggestion based on your goal and fitness level</p>", unsafe_allow_html=True)

st.divider()

# ---------------- INPUT CARD ----------------
st.markdown("<div class='card'>", unsafe_allow_html=True)

goal = st.selectbox(
    "🎯 Choose your fitness goal",
    ["Weight Loss", "Muscle Gain", "General Fitness"]
)

level = st.radio(
    "📊 Select your fitness level",
    ["Beginner", "Intermediate", "Advanced"],
    horizontal=True
)

st.markdown("</div>", unsafe_allow_html=True)

# ---------------- LOGIC ----------------
def get_workout_plan(goal: str, level: str) -> dict:
    plans = {
        "Weight Loss": {
            "Beginner": ("🚶 Brisk Walking", "20–30 mins daily", "Low impact fat burn"),
            "Intermediate": ("🏃 Cardio + Bodyweight", "30–40 mins", "Burn calories faster"),
            "Advanced": ("🔥 HIIT + Core", "40–45 mins", "Maximum fat loss"),
        },
        "Muscle Gain": {
            "Beginner": ("🏋️ Light Strength", "3 sets x 12 reps", "Build base strength"),
            "Intermediate": ("💪 Push–Pull Split", "4 sets x 10 reps", "Progressive overload"),
            "Advanced": ("🏋️‍♂️ Heavy Compound Lifts", "5 sets x 6 reps", "Muscle hypertrophy"),
        },
        "General Fitness": {
            "Beginner": ("🧘 Mobility + Walk", "25 mins", "Improve flexibility"),
            "Intermediate": ("⚖️ Strength + Cardio", "35 mins", "Balanced fitness"),
            "Advanced": ("🚀 Functional Training", "45 mins", "Overall performance"),
        },
    }
    name, duration, benefit = plans[goal][level]
    return {
        "Workout": name,
        "Duration": duration,
        "Benefit": benefit
    }

# ---------------- OUTPUT ----------------
if st.button("🚀 Generate Workout Plan"):
    result = get_workout_plan(goal, level)

    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.markdown(f"### {result['Workout']}")
    st.write(f"⏱ **Duration:** {result['Duration']}")
    st.write(f"✅ **Benefit:** {result['Benefit']}")
    st.markdown("</div>", unsafe_allow_html=True)

st.divider()
st.caption("✨ Built with Python & Streamlit | Demo-ready UI")
