import streamlit as st
import joblib
import numpy as np
import time

# Load trained model
model = joblib.load("model.pkl")

# Set page config
st.set_page_config(page_title="Credit Score Predictor", layout="centered")

st.markdown("""
    <style>
    html, body, [class*="css"] {
        background-image: url('https://images.unsplash.com/photo-1561414927-6d86591d0c4f?auto=format&fit=crop&w=1350&q=80');
        background-size: cover;
        background-attachment: fixed;
        background-position: center;
        color: white;
        font-family: 'Segoe UI', sans-serif;
    }

    .main-card {
        background-color: rgba(0, 0, 0, 0.75);
        padding: 2rem;
        border-radius: 16px;
        box-shadow: 0px 0px 15px #00e5ff66;
    }

    h1, h2, h3 {
        color: #00e5ff;
        text-align: center;
    }

    .stButton>button {
        background-color: #00e5ff;
        color: black;
        border-radius: 10px;
        font-weight: bold;
        width: 100%;
        height: 3em;
        transition: 0.3s ease;
    }

    .stButton>button:hover {
        background-color: #009ec3;
        color: white;
    }

    .footer {
        text-align: center;
        font-size: 13px;
        color: #cccccc;
        margin-top: 2rem;
    }

    .slideshow {
        font-size: 16px;
        color: #ffd700;
        background-color: rgba(18, 18, 18, 0.8);
        padding: 0.8rem;
        margin-bottom: 1rem;
        border-radius: 10px;
        text-align: center;
        box-shadow: 0 0 10px #ffd70033;
    }

    .tips {
        background-color: #1a1a1a;
        padding: 1rem;
        border-radius: 10px;
        font-size: 14px;
        color: #aaf2ff;
        margin-top: 20px;
    }
    </style>
""", unsafe_allow_html=True)

# -------- Finance Facts Slideshow --------
finance_facts = [
    "📊 79% of Indians don’t know their credit score.",
    "💳 Good score = Lower interest rates!",
    "🔐 Credit utilization under 30% boosts your score.",
    "📈 Checking your own score won’t hurt it.",
    "💼 Timely payments are 35% of your score formula."
]

# Simulate slideshow (rotating fact display)
placeholder = st.empty()
for fact in finance_facts:
    with placeholder.container():
        st.markdown(f"<div class='slideshow'>{fact}</div>", unsafe_allow_html=True)
    time.sleep(1.2)

# -------- Main App UI --------
st.markdown('<div class="main-card">', unsafe_allow_html=True)
st.title("💳 Credit Score Predictor")

age = st.number_input("🔢 Age", min_value=18, max_value=100)
income = st.number_input("💼 Monthly Income (₹)", min_value=1000)
loan = st.number_input("🏦 Loan Amount (₹)", min_value=0)
default = st.selectbox("❌ Any Loan Default?", ["No", "Yes"])
default = 1 if default == "Yes" else 0

if st.button("🚀 Predict Now"):
    input_data = np.array([[age, income, loan, default]])
    pred = model.predict(input_data)[0]

    score_map = {
        0: "🟥 Poor",
        1: "🟨 Average",
        2: "🟩 Good"
    }

    tips_map = {
        0: "Try reducing loan usage and never miss repayments.",
        1: "You're doing okay! Keep your credit utilization low.",
        2: "Excellent credit habits! Keep it up!"
    }

    st.success(f"🎯 Predicted Credit Score: {score_map[pred]}")
    st.markdown(f"<div class='tips'>{tips_map[pred]}</div>", unsafe_allow_html=True)

st.markdown('<div class="footer">ML Engine Developed by <b>Sahil Khan</b> | Powered by Streamlit & AI</div>', unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)
