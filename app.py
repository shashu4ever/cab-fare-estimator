import streamlit as st
import pandas as pd
import numpy as np
import joblib

st.set_page_config(page_title="Urban Cab Fare Estimator", page_icon="🚕", layout="centered")

# --- Next-Level Cyber-Glass 3D CSS ---
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@600;800&family=Outfit:wght@400;600;700;800;900&display=swap');

    html, body, [class*="css"] {
        font-family: 'Outfit', sans-serif !important;
    }

    /* 1. Deep Night City Background */
    .stApp {
        background:
            radial-gradient(circle at 20% 20%, rgba(14, 165, 233, 0.18), transparent 40%),
            radial-gradient(circle at 80% 80%, rgba(245, 158, 11, 0.18), transparent 40%),
            linear-gradient(rgba(6, 10, 22, 0.84), rgba(6, 10, 22, 0.94)),
            url("https://images.unsplash.com/photo-1449965408869-eaa3f722e40d?auto=format&fit=crop&w=1920&q=80");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
        color: #f8fafc;
        overflow-x: hidden;
    }

    #MainMenu, footer, header {visibility: hidden;}

    /* 2. 3D Infinite Moving Highway Grid */
    .scene-3d {
        position: fixed;
        inset: 0;
        perspective: 380px;
        overflow: hidden;
        pointer-events: none;
        z-index: 0;
    }
    .grid-3d {
        position: absolute;
        bottom: -28%;
        left: -50%;
        width: 200%;
        height: 100%;
        background-image:
            linear-gradient(to right, rgba(56, 189, 248, 0.25) 1px, transparent 1px),
            linear-gradient(to bottom, rgba(245, 158, 11, 0.32) 1px, transparent 1px);
        background-size: 56px 56px;
        transform: rotateX(74deg);
        transform-origin: center bottom;
        animation: roadMove 1.8s linear infinite;
        mask-image: linear-gradient(to top, rgba(0, 0, 0, 0.95) 10%, transparent 82%);
        -webkit-mask-image: linear-gradient(to top, rgba(0, 0, 0, 0.95) 10%, transparent 82%);
    }
    @keyframes roadMove {
        0% { background-position: 0 0; }
        100% { background-position: 0 56px; }
    }

    /* Ambient Neon Orbs */
    .orb {
        position: fixed;
        border-radius: 50%;
        filter: blur(85px);
        opacity: 0.32;
        pointer-events: none;
        z-index: 0;
        animation: orbFloat 9s ease-in-out infinite alternate;
    }
    .orb-1 { width: 340px; height: 340px; background: #f59e0b; top: 5%; left: 3%; }
    .orb-2 { width: 380px; height: 380px; background: #06b6d4; bottom: 5%; right: 3%; animation-delay: 2.5s; }
    @keyframes orbFloat {
        0% { transform: translate3d(0, 0, 0) scale(1); }
        100% { transform: translate3d(40px, -35px, 50px) scale(1.18); }
    }

    /* 3. Main Glassmorphic Container with Neon Rim */
    .block-container {
        position: relative;
        z-index: 2;
        background: rgba(11, 18, 34, 0.78);
        border: 1px solid rgba(56, 189, 248, 0.28);
        border-radius: 26px;
        padding: 2.2rem 2.5rem !important;
        margin-top: 1.8rem;
        margin-bottom: 2.2rem;
        box-shadow:
            0 30px 70px rgba(0, 0, 0, 0.72),
            0 0 35px rgba(14, 165, 233, 0.14),
            inset 0 1px 0 rgba(255, 255, 255, 0.16);
        backdrop-filter: blur(20px);
        animation: containerEnter 0.75s cubic-bezier(0.22, 1, 0.36, 1) forwards;
    }
    @keyframes containerEnter {
        0% { opacity: 0; transform: translateY(24px) scale(0.98); }
        100% { opacity: 1; transform: translateY(0) scale(1); }
    }

    /* 4. 3D Floating Hero Header */
    .hero-box {
        text-align: center;
        padding-bottom: 1.2rem;
        margin-bottom: 1.4rem;
        border-bottom: 1px solid rgba(255, 255, 255, 0.1);
        perspective: 900px;
    }
    .taxi-3d {
        display: inline-block;
        font-size: 3.3rem;
        margin-bottom: 0.15rem;
        filter: drop-shadow(0 14px 22px rgba(245, 158, 11, 0.65));
        animation: taxiFloat3D 3.2s ease-in-out infinite;
    }
    @keyframes taxiFloat3D {
        0%, 100% { transform: translateY(0px) rotateY(-16deg) rotateX(6deg); }
        50% { transform: translateY(-11px) rotateY(16deg) rotateX(-6deg); }
    }
    .hero-title {
        font-size: 2.15rem;
        font-weight: 900;
        letter-spacing: -0.5px;
        background: linear-gradient(90deg, #fde047, #f59e0b, #38bdf8, #a855f7, #fde047);
        background-size: 250% auto;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: textShimmer 5s linear infinite;
        margin-bottom: 0.3rem;
    }
    @keyframes textShimmer {
        0% { background-position: 0% center; }
        100% { background-position: 250% center; }
    }
    .hero-subtitle {
        color: #94a3b8;
        font-size: 0.96rem;
        font-weight: 400;
        margin: 0;
    }

    /* 5. Styled Pill Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
        background: rgba(15, 23, 42, 0.65);
        padding: 6px;
        border-radius: 14px;
        border: 1px solid rgba(255, 255, 255, 0.08);
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 10px;
        padding: 10px 18px;
        color: #94a3b8;
        font-weight: 700;
        transition: all 0.25s ease;
    }
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, rgba(245, 158, 11, 0.25), rgba(14, 165, 233, 0.25)) !important;
        color: #ffffff !important;
        border: 1px solid rgba(56, 189, 248, 0.45) !important;
        box-shadow: 0 4px 15px rgba(14, 165, 233, 0.25);
    }

    /* 6. Inputs, Selectboxes & Metric Cards */
    label, .stSelectbox label, .stSlider label {
        color: #e2e8f0 !important;
        font-weight: 600 !important;
        font-size: 0.9rem !important;
        letter-spacing: 0.2px;
    }
    div[data-baseweb="select"] > div {
        background: rgba(15, 23, 42, 0.78) !important;
        border: 1px solid rgba(148, 163, 184, 0.25) !important;
        border-radius: 12px !important;
        color: #f8fafc !important;
        transition: border-color 0.2s ease, box-shadow 0.2s ease;
    }
    div[data-baseweb="select"] > div:hover {
        border-color: rgba(56, 189, 248, 0.6) !important;
        box-shadow: 0 0 12px rgba(56, 189, 248, 0.18);
    }

    div[data-testid="stMetric"] {
        background: rgba(15, 23, 42, 0.72);
        border: 1px solid rgba(255, 255, 255, 0.12);
        border-radius: 16px;
        padding: 14px 18px;
        box-shadow: 0 10px 25px rgba(0, 0, 0, 0.3);
        transition: transform 0.25s ease, border-color 0.25s ease;
    }
    div[data-testid="stMetric"]:hover {
        transform: translateY(-4px);
        border-color: rgba(245, 158, 11, 0.55);
    }
    div[data-testid="stMetricValue"] {
        font-family: 'JetBrains Mono', monospace !important;
        color: #ffffff !important;
        font-weight: 800 !important;
    }

    /* 7. Tactile 3D Neon Button with Gloss Sweep */
    div.stButton > button[kind="primary"] {
        position: relative;
        overflow: hidden;
        background: linear-gradient(135deg, #f59e0b 0%, #ea580c 55%, #db2777 100%);
        color: #ffffff;
        font-weight: 800;
        font-size: 1.08rem;
        letter-spacing: 0.6px;
        border: none;
        border-radius: 14px;
        padding: 0.85rem 1.5rem;
        margin-top: 0.9rem;
        box-shadow:
            0 6px 0 #881337,
            0 16px 32px rgba(234, 88, 12, 0.45);
        transition: transform 0.18s ease, box-shadow 0.18s ease;
    }
    div.stButton > button[kind="primary"]::after {
        content: "";
        position: absolute;
        top: 0; left: -120%;
        width: 65%; height: 100%;
        background: linear-gradient(120deg, transparent, rgba(255, 255, 255, 0.42), transparent);
        transform: skewX(-25deg);
        animation: btnShine 3s infinite;
    }
    @keyframes btnShine {
        0% { left: -120%; }
        45%, 100% { left: 160%; }
    }
    div.stButton > button[kind="primary"]:hover {
        transform: translateY(-3px);
        box-shadow:
            0 9px 0 #881337,
            0 22px 40px rgba(245, 158, 11, 0.6);
    }
    div.stButton > button[kind="primary"]:active {
        transform: translateY(4px);
        box-shadow:
            0 2px 0 #881337,
            0 6px 14px rgba(245, 158, 11, 0.35);
    }

    /* 8. Holographic 3D Fare Receipt Card */
    .fare-stage { perspective: 1200px; margin-top: 1.5rem; }
    .fare-card {
        position: relative;
        overflow: hidden;
        background: linear-gradient(135deg, rgba(16, 185, 129, 0.2), rgba(14, 165, 233, 0.18), rgba(168, 85, 247, 0.15));
        border: 1px solid rgba(52, 211, 153, 0.55);
        border-radius: 22px;
        padding: 1.8rem 1.5rem;
        text-align: center;
        box-shadow:
            0 24px 50px rgba(0, 0, 0, 0.5),
            0 0 30px rgba(16, 185, 129, 0.18),
            inset 0 1px 0 rgba(255, 255, 255, 0.28);
        animation: cardFlipIn 0.7s cubic-bezier(0.22, 1, 0.36, 1) forwards;
        transition: transform 0.35s ease, box-shadow 0.35s ease;
    }
    .fare-card:hover {
        transform: rotateX(5deg) rotateY(-5deg) translateY(-6px) scale(1.01);
        box-shadow:
            0 30px 60px rgba(16, 185, 129, 0.3),
            inset 0 1px 0 rgba(255, 255, 255, 0.38);
    }
    .fare-card::before {
        content: "";
        position: absolute;
        inset: -60%;
        background: conic-gradient(from 0deg, transparent, rgba(255, 255, 255, 0.11), transparent 28%);
        animation: holoSpin 7s linear infinite;
        pointer-events: none;
    }
    @keyframes cardFlipIn {
        0% { opacity: 0; transform: rotateX(-38deg) translateY(32px) scale(0.92); }
        100% { opacity: 1; transform: rotateX(0deg) translateY(0) scale(1); }
    }
    @keyframes holoSpin {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }
    .fare-label {
        position: relative;
        font-size: 0.86rem;
        text-transform: uppercase;
        letter-spacing: 2px;
        color: #6ee7b7;
        font-weight: 800;
    }
    .fare-amount {
        position: relative;
        font-family: 'JetBrains Mono', monospace !important;
        font-size: 3.1rem;
        font-weight: 800;
        color: #ffffff;
        text-shadow: 0 0 24px rgba(52, 211, 153, 0.65);
        margin: 0.2rem 0;
    }
    .fare-usd {
        position: relative;
        font-family: 'JetBrains Mono', monospace !important;
        font-size: 1.02rem;
        color: #cbd5e1;
    }
    .split-badge {
        position: relative;
        display: inline-block;
        margin-top: 0.7rem;
        background: rgba(56, 189, 248, 0.22);
        border: 1px solid rgba(56, 189, 248, 0.55);
        color: #bae6fd;
        padding: 6px 15px;
        border-radius: 999px;
        font-size: 0.88rem;
        font-weight: 700;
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
        background: rgba(15, 23, 42, 0.65);
        border: 1px solid rgba(255, 255, 255, 0.18);
        color: #f8fafc;
        padding: 5px 14px;
        border-radius: 999px;
        font-size: 0.82rem;
        font-weight: 600;
    }
    .surge-badge {
        position: relative;
        display: inline-block;
        margin-top: 1rem;
        background: rgba(245, 158, 11, 0.22);
        border: 1px solid rgba(251, 191, 36, 0.65);
        color: #fde68a;
        padding: 7px 16px;
        border-radius: 10px;
        font-size: 0.86rem;
        font-weight: 700;
        animation: pulseGlow 2s ease-in-out infinite;
    }
    @keyframes pulseGlow {
        0%, 100% { box-shadow: 0 0 8px rgba(245, 158, 11, 0.35); }
        50% { box-shadow: 0 0 22px rgba(245, 158, 11, 0.75); }
    }
</style>

<div class="scene-3d"><div class="grid-3d"></div></div>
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
USD_TO_INR = 84.0

if "history" not in st.session_state:
    st.session_state.history = []

def predict_fare_usd(provider, tier, dist, surge_mult, hr, dow):
    input_df = pd.DataFrame(0, index=[0], columns=model_columns)
    input_df["distance"] = dist
    input_df["surge_multiplier"] = surge_mult
    input_df["hour_of_day"] = hr
    input_df["day_of_week"] = dow
    input_df["is_weekend"] = 1 if dow in [5, 6] else 0

    cab_col = f"cab_type_{provider}"
    tier_col = f"name_{tier}"
    if cab_col in input_df.columns:
        input_df[cab_col] = 1
    if tier_col in input_df.columns:
        input_df[tier_col] = 1

    input_scaled = scaler.transform(input_df)
    return float(model.predict(input_scaled)[0])

TRANSLATIONS = {
    "English": {
        "title": "Urban Ride-Share Fare Estimator",
        "subtitle": "Real-time fare prediction powered by Random Forest Regression",
        "tab_est": "🚕 Fare Estimator",
        "tab_ml": "📊 ML Insights",
        "provider": "Provider",
        "tier": "Ride Tier",
        "distance": "Trip Distance (miles)",
        "surge": "Surge Multiplier",
        "hour": "Hour of Day (0 - 23)",
        "day": "Day of Week",
        "split": "Split Fare (Passengers)",
        "days": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
        "button": "Estimate Fare",
        "result": "Estimated Fare",
        "per_person": "Per Person",
        "surge_warn": "⚡ Includes {surge}x dynamic surge pricing",
        "compare_title": "⚔️ Uber vs. Lyft Comparison",
        "chart_title": "📈 24-Hour Price Trend (Best Time to Ride)",
        "history_title": "🧾 Recent Estimates"
    },
    "ಕನ್ನಡ (Kannada)": {
        "title": "ನಗರ ಕ್ಯಾಬ್ ದರ ಅಂದಾಜುಗಾರ",
        "subtitle": "ರಾಂಡಮ್ ಫಾರೆಸ್ಟ್ (Random Forest) ಮಾದರಿಯನ್ನು ಬಳಸಿ ಪ್ರಯಾಣದ ದರವನ್ನು ಅಂದಾಜಿಸಿ",
        "tab_est": "🚕 ದರ ಅಂದಾಜು",
        "tab_ml": "📊 ML ವಿಶ್ಲೇಷಣೆ",
        "provider": "ಸೇವಾ ಸಂಸ್ಥೆ",
        "tier": "ವಾಹನದ ವಿಧ",
        "distance": "ಪ್ರಯಾಣದ ದೂರ (ಮೈಲುಗಳು)",
        "surge": "ಸರ್ಜ್ ಗುಣಕ (Surge Multiplier)",
        "hour": "ದಿನದ ಗಂಟೆ (0 - 23)",
        "day": "ವಾರದ ದಿನ",
        "split": "ಪ್ರಯಾಣಿಕರ ಸಂಖ್ಯೆ (ದರ ಹಂಚಿಕೆ)",
        "days": ["ಸೋಮವಾರ", "ಮಂಗಳವಾರ", "ಬುಧವಾರ", "ಗುರುವಾರ", "ಶುಕ್ರವಾರ", "ಶನಿವಾರ", "ಭಾನುವಾರ"],
        "button": "ದರವನ್ನು ಅಂದಾಜಿಸಿ",
        "result": "ಅಂದಾಜು ದರ",
        "per_person": "ಪ್ರತಿ ವ್ಯಕ್ತಿಗೆ",
        "surge_warn": "⚡ {surge}x ಹೆಚ್ಚುವರಿ ಸರ್ಜ್ ದರವನ್ನು ಒಳಗೊಂಡಿದೆ",
        "compare_title": "⚔️ Uber vs. Lyft ಹೋಲಿಕೆ",
        "chart_title": "📈 24 ಗಂಟೆಗಳ ದರದ ಗ್ರಾಫ್ (ಕಡಿಮೆ ದರದ ಸಮಯ)",
        "history_title": "🧾 ಇತ್ತೀಚಿನ ಅಂದಾಜುಗಳು"
    },
    "हिन्दी (Hindi)": {
        "title": "अर्बन कैब किराया अनुमानक",
        "subtitle": "प्रशिक्षित रैंडम फॉरेस्ट (Random Forest) मॉडल द्वारा यात्रा किराए का अनुमान",
        "tab_est": "🚕 किराया अनुमान",
        "tab_ml": "📊 ML विश्लेषण",
        "provider": "सेवा प्रदाता",
        "tier": "राइड का प्रकार",
        "distance": "यात्रा की दूरी (मील)",
        "surge": "सर्ज गुणक (Surge Multiplier)",
        "hour": "दिन का समय (0 - 23 घंटे)",
        "day": "सप्ताह का दिन",
        "split": "यात्रियों की संख्या (किराया बांटें)",
        "days": ["सोमवार", "मंगलवार", "बुधवार", "गुरुवार", "शुक्रवार", "शनिवार", "रविवार"],
        "button": "किराया अनुमानित करें",
        "result": "अनुमानित किराया",
        "per_person": "प्रति व्यक्ति",
        "surge_warn": "⚡ इसमें {surge}x डायनामिक सर्ज प्राइसिंग शामिल है",
        "compare_title": "⚔️ Uber बनाम Lyft तुलना",
        "chart_title": "📈 24-घंटे का किराया ट्रेंड (सबसे सस्ता समय)",
        "history_title": "🧾 हाल के अनुमान"
    }
}

TIER_OPTIONS = {
    "Uber": ["UberPool", "UberX", "UberXL", "WAV", "Black", "Black SUV"],
    "Lyft": ["Shared", "Lyft", "Lyft XL", "Lux", "Lux Black", "Lux Black XL"]
}

EQUIVALENT_TIER = {
    "UberPool": ("Lyft", "Shared"),
    "UberX": ("Lyft", "Lyft"),
    "UberXL": ("Lyft", "Lyft XL"),
    "WAV": ("Lyft", "Lyft"),
    "Black": ("Lyft", "Lux Black"),
    "Black SUV": ("Lyft", "Lux Black XL"),
    "Shared": ("Uber", "UberPool"),
    "Lyft": ("Uber", "UberX"),
    "Lyft XL": ("Uber", "UberXL"),
    "Lux": ("Uber", "Black"),
    "Lux Black": ("Uber", "Black"),
    "Lux Black XL": ("Uber", "Black SUV"),
}

lang = st.selectbox("🌐 Language / ಭಾಷೆ / भाषा", list(TRANSLATIONS.keys()))
t = TRANSLATIONS[lang]

st.markdown(
    f'<div class="hero-box">'
    f'<div class="taxi-3d">🚕</div>'
    f'<div class="hero-title">{t["title"]}</div>'
    f'<p class="hero-subtitle">{t["subtitle"]}</p>'
    f'</div>',
    unsafe_allow_html=True
)

tab1, tab2 = st.tabs([t["tab_est"], t["tab_ml"]])

# ===================== TAB 1: FARE ESTIMATOR =====================
with tab1:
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

    passengers = st.slider(t["split"], min_value=1, max_value=4, value=1)

    if st.button(t["button"], type="primary", use_container_width=True):
        fare_usd = predict_fare_usd(cab_type, ride_tier, distance, surge, hour, day_of_week)
        fare_inr = fare_usd * USD_TO_INR
        per_person_inr = fare_inr / passengers

        surge_html = f'<div class="surge-badge">{t["surge_warn"].format(surge=surge)}</div>' if surge > 1.0 else ""
        split_html = (
            f'<div class="split-badge">👥 {t["per_person"]}: ₹{per_person_inr:.0f} ({passengers}x)</div>'
            if passengers > 1 else ""
        )

        fare_card_html = (
            f'<div class="fare-stage">'
            f'<div class="fare-card">'
            f'<div class="fare-label">{t["result"]}</div>'
            f'<div class="fare-amount">₹{fare_inr:.0f}</div>'
            f'<div class="fare-usd">≈ ${fare_usd:.2f} USD</div>'
            f'{split_html}'
            f'<div class="pill-row">'
            f'<span class="pill">🚘 {cab_type} • {ride_tier}</span>'
            f'<span class="pill">📍 {distance} mi</span>'
            f'<span class="pill">🕒 {hour:02d}:00 • {day_name}</span>'
            f'</div>'
            f'{surge_html}'
            f'</div>'
            f'</div>'
        )
        st.markdown(fare_card_html, unsafe_allow_html=True)

        # Side-by-Side Comparison
        alt_provider, alt_tier = EQUIVALENT_TIER[ride_tier]
        alt_usd = predict_fare_usd(alt_provider, alt_tier, distance, surge, hour, day_of_week)
        alt_inr = alt_usd * USD_TO_INR
        diff_inr = abs(fare_inr - alt_inr)

        st.subheader(t["compare_title"])
        c1, c2 = st.columns(2)
        c1.metric(f"{cab_type} ({ride_tier})", f"₹{fare_inr:.0f}", f"${fare_usd:.2f}")
        c2.metric(f"{alt_provider} ({alt_tier})", f"₹{alt_inr:.0f}", f"${alt_usd:.2f}")

        if fare_inr < alt_inr:
            st.success(f"✅ **{cab_type} ({ride_tier})** is cheaper by **₹{diff_inr:.0f}**!")
        elif alt_inr < fare_inr:
            st.info(f"💡 Switch to **{alt_provider} ({alt_tier})** to save **₹{diff_inr:.0f}**!")
        else:
            st.info("⚖️ Both providers have the exact same estimated fare.")

        # 24-Hour Price Trend
        st.subheader(t["chart_title"])
        hourly_fares = [
            round(predict_fare_usd(cab_type, ride_tier, distance, surge, h, day_of_week) * USD_TO_INR, 0)
            for h in range(24)
        ]
        chart_df = pd.DataFrame({"Hour": [f"{h:02d}:00" for h in range(24)], "Fare (₹)": hourly_fares}).set_index("Hour")
        best_hour = int(np.argmin(hourly_fares))
        st.line_chart(chart_df, height=230)
        st.caption(f"🕒 Cheapest hour on {day_name}: **{best_hour:02d}:00** (₹{hourly_fares[best_hour]:.0f})")

        # Save to History
        st.session_state.history.insert(0, {
            "Provider": cab_type,
            "Tier": ride_tier,
            "Distance (mi)": distance,
            "Surge": f"{surge}x",
            "Time": f"{hour:02d}:00",
            "Day": day_name,
            "Total (₹)": round(fare_inr),
            "Per Person (₹)": round(per_person_inr)
        })

    if st.session_state.history:
        st.divider()
        st.subheader(t["history_title"])
        hist_df = pd.DataFrame(st.session_state.history)
        st.dataframe(hist_df, use_container_width=True, hide_index=True)

        csv_data = hist_df.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="⬇️ Download History (CSV)",
            data=csv_data,
            file_name="cab_fare_estimates.csv",
            mime="text/csv",
            use_container_width=True
        )

# ===================== TAB 2: ML INSIGHTS =====================
with tab2:
    st.subheader("🌲 Random Forest Feature Importance")
    st.write("Top features driving fare predictions in the deployed model:")

    if hasattr(model, "feature_importances_"):
        imp_df = pd.DataFrame({
            "Feature": model_columns,
            "Importance": model.feature_importances_
        }).sort_values("Importance", ascending=False).head(10).set_index("Feature")
        st.bar_chart(imp_df, height=300)

    st.subheader("⚙️ Deployed Model Summary")
    st.markdown("""
    - **Algorithm:** Random Forest Regressor (selected over Linear Regression, Ridge, and KNN)
    - **Feature Selection:** Validated using Mutual Information & Lasso (L1) Regularization
    - **Key Inputs:** Trip Distance, Surge Multiplier, Ride Tier, Provider, Hour of Day, Weekend Flag
    - **Inference Pipeline:** StandardScaler → Random Forest → Dual Currency Output (USD & INR)
    """)