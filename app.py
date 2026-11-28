import streamlit as st
import pandas as pd
import joblib

st.set_page_config(page_title="Urban Cab Fare Estimator", page_icon="🚕", layout="centered")

# --- Advanced 3D CSS + Background Image ---
st.markdown("""
<style>
    /* 1. Main Background with City Night Photo */
    .stApp {
        background:
            linear-gradient(rgba(10, 15, 30, 0.78), rgba(10, 15, 30, 0.90)),
            url("https://images.unsplash.com/photo-1449965408869-eaa3f722e40d?auto=format&fit=crop&w=1920&q=80");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
        color: #f8fafc;
        overflow-x: hidden;
    }

    /* Hide default Streamlit chrome */
    #MainMenu, footer, header {visibility: hidden;}

    /* 2. Full-Screen 3D Perspective Moving Highway Grid */
    .scene-3d {
        position: fixed;
        inset: 0;
        perspective: 420px;
        overflow: hidden;
        pointer-events: none;
        z-index: 0;
    }
    .grid-3d {
        position: absolute;
        bottom: -25%;
        left: -50%;
        width: 200%;
        height: 95%;
        background-image:
            linear-gradient(to right, rgba(56, 189, 248, 0.22) 1px, transparent 1px),
            linear-gradient(to bottom, rgba(245, 158, 11, 0.28) 1px, transparent 1px);
        background-size: 60px 60px;
        transform: rotateX(72deg);
        transform-origin: center bottom;
        animation: roadMove 2.2s linear infinite;
        mask-image: linear-gradient(to top, rgba(0, 0, 0, 0.9) 15%, transparent 85%);
        -webkit-mask-image: linear-gradient(to top, rgba(0, 0, 0, 0.9) 15%, transparent 85%);
    }
    @keyframes roadMove {
        0% { background-position: 0 0; }
        100% { background-position: 0 60px; }
    }

    /* Floating 3D Ambient Orbs */
    .orb {
        position: fixed;
        border-radius: 50%;
        filter: blur(70px);
        opacity: 0.35;
        pointer-events: none;
        z-index: 0;
        animation: orbFloat 8s ease-in-out infinite alternate;
    }
    .orb-1 {
        width: 300px; height: 300px;
        background: #f59e0b;
        top: 8%; left: 5%;
    }
    .orb-2 {
        width: 340px; height: 340px;
        background: #0ea5e9;
        bottom: 10%; right: 5%;
        animation-delay: 2s;
    }
    @keyframes orbFloat {
        0% { transform: translate3d(0, 0, 0) scale(1); }
        100% { transform: translate3d(35px, -30px, 40px) scale(1.15); }
    }

    /* 3. Elevated Glassmorphic App Container */
    .block-container {
        position: relative;
        z-index: 2;
        background: rgba(15, 23, 42, 0.72);
        border: 1px solid rgba(255, 255, 255, 0.14);
        border-radius: 24px;
        padding: 2.2rem 2.5rem !important;
        margin-top: 2rem;
        margin-bottom: 2rem;
        box-shadow:
            0 25px 60px rgba(0, 0, 0, 0.6),
            inset 0 1px 0 rgba(255, 255, 255, 0.15);
        backdrop-filter: blur(16px);
        animation: containerRise 0.8s cubic-bezier(0.22, 1, 0.36, 1) forwards;
    }
    @keyframes containerRise {
        0% { opacity: 0; transform: translateY(30px) scale(0.97); }
        100% { opacity: 1; transform: translateY(0) scale(1); }
    }

    /* 4. 3D Floating Hero Header & Taxi Emblem */
    .hero-box {
        text-align: center;
        padding-bottom: 1.2rem;
        margin-bottom: 1.5rem;
        border-bottom: 1px solid rgba(255, 255, 255, 0.1);
        perspective: 800px;
    }
    .taxi-3d {
        display: inline-block;
        font-size: 3.2rem;
        margin-bottom: 0.2rem;
        filter: drop-shadow(0 12px 18px rgba(245, 158, 11, 0.55));
        animation: taxiFloat3D 3.5s ease-in-out infinite;
        transform-style: preserve-3d;
    }
    @keyframes taxiFloat3D {
        0%, 100% { transform: translateY(0px) rotateY(-14deg) rotateX(6deg); }
        50% { transform: translateY(-10px) rotateY(14deg) rotateX(-6deg); }
    }
    .hero-title {
        font-size: 2.05rem;
        font-weight: 800;
        background: linear-gradient(90deg, #fde047, #f59e0b, #38bdf8, #fde047);
        background-size: 200% auto;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: textShimmer 4s linear infinite;
        margin-bottom: 0.35rem;
    }
    @keyframes textShimmer {
        0% { background-position: 0% center; }
        100% { background-position: 200% center; }
    }
    .hero-subtitle {
        color: #cbd5e1;
        font-size: 0.96rem;
        margin: 0;
    }

    /* Widget Labels */
    label, .stSelectbox label, .stSlider label {
        color: #f1f5f9 !important;
        font-weight: 600 !important;
        font-size: 0.92rem !important;
        letter-spacing: 0.3px;
    }

    /* 5. Tactile 3D Extruded Button with Gloss Sweep */
    div.stButton > button[kind="primary"] {
        position: relative;
        overflow: hidden;
        background: linear-gradient(135deg, #f59e0b 0%, #ea580c 100%);
        color: #ffffff;
        font-weight: 800;
        font-size: 1.08rem;
        letter-spacing: 0.5px;
        border: none;
        border-radius: 14px;
        padding: 0.85rem 1.5rem;
        margin-top: 1rem;
        box-shadow:
            0 6px 0 #9a3412,
            0 14px 28px rgba(245, 158, 11, 0.4);
        transition: transform 0.18s ease, box-shadow 0.18s ease;
    }
    div.stButton > button[kind="primary"]::after {
        content: "";
        position: absolute;
        top: 0; left: -120%;
        width: 70%; height: 100%;
        background: linear-gradient(120deg, transparent, rgba(255, 255, 255, 0.38), transparent);
        transform: skewX(-25deg);
        animation: btnShine 3.2s infinite;
    }
    @keyframes btnShine {
        0% { left: -120%; }
        45%, 100% { left: 160%; }
    }
    div.stButton > button[kind="primary"]:hover {
        transform: translateY(-3px);
        box-shadow:
            0 9px 0 #9a3412,
            0 20px 36px rgba(245, 158, 11, 0.6);
        background: linear-gradient(135deg, #fbbf24 0%, #f97316 100%);
    }
    div.stButton > button[kind="primary"]:active {
        transform: translateY(4px);
        box-shadow:
            0 2px 0 #9a3412,
            0 6px 14px rgba(245, 158, 11, 0.35);
    }

    /* 6. 3D Flip-In Holographic Fare Result Card */
    .fare-stage {
        perspective: 1100px;
        margin-top: 1.6rem;
    }
    .fare-card {
        position: relative;
        overflow: hidden;
        background: linear-gradient(135deg, rgba(16, 185, 129, 0.22), rgba(14, 165, 233, 0.18));
        border: 1px solid rgba(52, 211, 153, 0.55);
        border-radius: 20px;
        padding: 1.7rem;
        text-align: center;
        transform-style: preserve-3d;
        box-shadow:
            0 20px 45px rgba(0, 0, 0, 0.45),
            inset 0 1px 0 rgba(255, 255, 255, 0.25);
        animation: cardFlipIn 0.75s cubic-bezier(0.22, 1, 0.36, 1) forwards;
        transition: transform 0.35s ease, box-shadow 0.35s ease;
    }
    .fare-card:hover {
        transform: rotateX(5deg) rotateY(-5deg) translateY(-6px) scale(1.015);
        box-shadow:
            0 28px 55px rgba(16, 185, 129, 0.28),
            inset 0 1px 0 rgba(255, 255, 255, 0.35);
    }
    .fare-card::before {
        content: "";
        position: absolute;
        inset: -50%;
        background: conic-gradient(from 0deg, transparent, rgba(255, 255, 255, 0.12), transparent 30%);
        animation: holoSpin 6s linear infinite;
        pointer-events: none;
    }
    @keyframes cardFlipIn {
        0% { opacity: 0; transform: rotateX(-38deg) translateY(35px) scale(0.92); }
        100% { opacity: 1; transform: rotateX(0deg) translateY(0) scale(1); }
    }
    @keyframes holoSpin {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }
    .fare-label {
        position: relative;
        font-size: 0.9rem;
        text-transform: uppercase;
        letter-spacing: 1.5px;
        color: #6ee7b7;
        font-weight: 700;
        margin-bottom: 0.35rem;
    }
    .fare-amount {
        position: relative;
        font-size: 2.85rem;
        font-weight: 900;
        color: #ffffff;
        text-shadow: 0 4px 18px rgba(16, 185, 129, 0.55);
        margin: 0.2rem 0;
    }
    .fare-usd {
        position: relative;
        font-size: 1.05rem;
        color: #e2e8f0;
        font-weight: 500;
    }
    .pill-row {
        position: relative;
        display: flex;
        justify-content: center;
        flex-wrap: wrap;
        gap: 8px;
        margin-top: 1.1rem;
    }
    .pill {
        background: rgba(15, 23, 42, 0.55);
        border: 1px solid rgba(255, 255, 255, 0.18);
        color: #f8fafc;
        padding: 5px 13px;
        border-radius: 999px;
        font-size: 0.82rem;
        font-weight: 600;
        transition: transform 0.2s ease;
    }
    .pill:hover {
        transform: translateY(-2px) scale(1.04);
    }
    .surge-badge {
        position: relative;
        display: inline-block;
        margin-top: 1rem;
        background: rgba(245, 158, 11, 0.22);
        border: 1px solid rgba(251, 191, 36, 0.65);
        color: #fde68a;
        padding: 7px 15px;
        border-radius: 10px;
        font-size: 0.88rem;
        font-weight: 700;
        animation: pulseGlow 2s ease-in-out infinite;
    }
    @keyframes pulseGlow {
        0%, 100% { box-shadow: 0 0 8px rgba(245, 158, 11, 0.3); }
        50% { box-shadow: 0 0 20px rgba(245, 158, 11, 0.7); }
    }
</style>

<!-- 3D Animated Background Elements -->
<div class="scene-3d">
    <div class="grid-3d"></div>
</div>
<div class="orb orb-1"></div>
<div class="orb orb-2"></div>
""", unsafe_allow_html=True)

@st.cache_resource
def load_artifacts():
    model = joblib.load("models/best_fare_model.pkl")
    scaler = joblib.load("models/scaler.pkl")
    model_columns = joblib.load("models/model_columns.pkl")
    return model, scaler, model_columns

model, scaler, model_columns = load_artifacts()

TRANSLATIONS = {
    "English": {
        "title": "Urban Ride-Share Fare Estimator",
        "subtitle": "Real-time fare prediction powered by Random Forest Regression",
        "provider": "Provider",
        "tier": "Ride Tier",
        "distance": "Trip Distance (miles)",
        "surge": "Surge Multiplier",
        "hour": "Hour of Day (0 - 23)",
        "day": "Day of Week",
        "days": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
        "button": "Estimate Fare",
        "result": "Estimated Fare",
        "surge_warn": "⚡ Includes {surge}x dynamic surge pricing"
    },
    "ಕನ್ನಡ (Kannada)": {
        "title": "ನಗರ ಕ್ಯಾಬ್ ದರ ಅಂದಾಜುಗಾರ",
        "subtitle": "ರಾಂಡಮ್ ಫಾರೆಸ್ಟ್ (Random Forest) ಮಾದರಿಯನ್ನು ಬಳಸಿ ಪ್ರಯಾಣದ ದರವನ್ನು ಅಂದಾಜಿಸಿ",
        "provider": "ಸೇವಾ ಸಂಸ್ಥೆ",
        "tier": "ವಾಹನದ ವಿಧ",
        "distance": "ಪ್ರಯಾಣದ ದೂರ (ಮೈಲುಗಳು)",
        "surge": "ಸರ್ಜ್ ಗುಣಕ (Surge Multiplier)",
        "hour": "ದಿನದ ಗಂಟೆ (0 - 23)",
        "day": "ವಾರದ ದಿನ",
        "days": ["ಸೋಮವಾರ", "ಮಂಗಳವಾರ", "ಬುಧವಾರ", "ಗುರುವಾರ", "ಶುಕ್ರವಾರ", "ಶನಿವಾರ", "ಭಾನುವಾರ"],
        "button": "ದರವನ್ನು ಅಂದಾಜಿಸಿ",
        "result": "ಅಂದಾಜು ದರ",
        "surge_warn": "⚡ {surge}x ಹೆಚ್ಚುವರಿ ಸರ್ಜ್ ದರವನ್ನು ಒಳಗೊಂಡಿದೆ"
    },
    "हिन्दी (Hindi)": {
        "title": "अर्बन कैब किराया अनुमानक",
        "subtitle": "प्रशिक्षित रैंडम फॉरेस्ट (Random Forest) मॉडल द्वारा यात्रा किराए का अनुमान",
        "provider": "सेवा प्रदाता",
        "tier": "राइड का प्रकार",
        "distance": "यात्रा की दूरी (मील)",
        "surge": "सर्ज गुणक (Surge Multiplier)",
        "hour": "दिन का समय (0 - 23 घंटे)",
        "day": "सप्ताह का दिन",
        "days": ["सोमवार", "मंगलवार", "बुधवार", "गुरुवार", "शुक्रवार", "शनिवार", "रविवार"],
        "button": "किराया अनुमानित करें",
        "result": "अनुमानित किराया",
        "surge_warn": "⚡ इसमें {surge}x डायनामिक सर्ज प्राइसिंग शामिल है"
    }
}

# Language Switcher
lang = st.selectbox("🌐 Language / ಭಾಷೆ / भाषा", list(TRANSLATIONS.keys()))
t = TRANSLATIONS[lang]

# 3D Animated Hero Header
st.markdown(f"""
<div class="hero-box">
    <div class="taxi-3d">🚕</div>
    <div class="hero-title">{t["title"]}</div>
    <p class="hero-subtitle">{t["subtitle"]}</p>
</div>
""", unsafe_allow_html=True)

TIER_OPTIONS = {
    "Uber": ["UberPool", "UberX", "UberXL", "WAV", "Black", "Black SUV"],
    "Lyft": ["Shared", "Lyft", "Lyft XL", "Lux", "Lux Black", "Lux Black XL"]
}

# Input Controls
col1, col2 = st.columns(2, gap="medium")

with col1:
    cab_type = st.selectbox(t["provider"], ["Uber", "Lyft"])
    ride_tier = st.selectbox(t["tier"], TIER_OPTIONS[cab_type])
    distance = st.slider(t["distance"], min_value=0.5, max_value=15.0, value=3.0, step=0.1)

with col2:
    surge = st.selectbox(t["surge"], [1.0, 1.25, 1.5, 1.75, 2.0, 2.5])
    hour = st.slider(t["hour"], min_value=0, max_value=23, value=18)
    day_name = st.selectbox(t["day"], t["days"])
    day_of_week = t["days"].index(day_name)

# Prediction Action
if st.button(t["button"], type="primary", use_container_width=True):
    input_df = pd.DataFrame(0, index=[0], columns=model_columns)

    input_df["distance"] = distance
    input_df["surge_multiplier"] = surge
    input_df["hour_of_day"] = hour
    input_df["day_of_week"] = day_of_week
    input_df["is_weekend"] = 1 if day_of_week in [5, 6] else 0

    cab_col = f"cab_type_{cab_type}"
    tier_col = f"name_{ride_tier}"

    if cab_col in input_df.columns:
        input_df[cab_col] = 1
    if tier_col in input_df.columns:
        input_df[tier_col] = 1

    input_scaled = scaler.transform(input_df)
    predicted_fare_usd = model.predict(input_scaled)[0]
    predicted_fare_inr = predicted_fare_usd * 84.0

    surge_html = (
        f'<div class="surge-badge">{t["surge_warn"].format(surge=surge)}</div>'
        if surge > 1.0 else ""
    )

    st.markdown(f"""
    <div class="fare-stage">
        <div class="fare-card">
            <div class="fare-label">{t["result"]}</div>
            <div class="fare-amount">₹{predicted_fare_inr:.0f}</div>
            <div class="fare-usd">≈ ${predicted_fare_usd:.2f} USD</div>
            <div class="pill-row">
                <span class="pill">🚘 {cab_type} • {ride_tier}</span>
                <span class="pill">📍 {distance} mi</span>
                <span class="pill">🕒 {hour:02d}:00 • {day_name}</span>
            </div>
            {surge_html}
        </div>
    </div>
    """, unsafe_allow_html=True)