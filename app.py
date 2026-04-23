import streamlit as st
import pandas as pd
import joblib
# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="Accident Severity AI",
    page_icon="🚦",   # ✅ Back to neutral icon
    layout="centered"
)
# -----------------------------
# CLEAN DARK THEME 🔥
# -----------------------------
st.markdown("""
<style>
.main {
    background-color: #121212;
    color: white;
}
.stButton>button {
    background-color: #1DB954;
    color: black;
    border-radius: 25px;
    height: 3em;
    font-size: 16px;
    font-weight: bold;
    border: none;
}
.hero-box {
    padding: 30px;
    border-radius: 15px;
    background-color: #1DB954;
    text-align: center;
    color: black;
    font-weight: bold;
    font-size: 30px;
}
.confidence {
    text-align: center;
    font-size: 18px;
    color: #b3b3b3;
}
</style>
""", unsafe_allow_html=True)
# -----------------------------
# LOAD MODEL
# -----------------------------
model = joblib.load("accident_severity_model.pkl")
model_columns = joblib.load("model_features.pkl")
severity_labels = joblib.load("severity_labels.pkl")
# -----------------------------
# HEADER ✅ CLEAN & ACADEMIC
# -----------------------------
st.title("Accident Severity Prediction System")
st.caption("Predictive Injury Risk Intelligence")
st.divider()
# -----------------------------
# INPUTS
# -----------------------------
weather = st.selectbox("Weather Condition", [
    "CLEAR", "RAIN", "SNOW", "FOG/SMOKE/HAZE", "CLOUDY/OVERCAST"
])
lighting = st.selectbox("Lighting Condition", [
    "DAYLIGHT", "DARKNESS, LIGHTED ROAD", "DUSK", "DAWN"
])
road_surface = st.selectbox("Road Surface Condition", [
    "DRY", "WET", "SNOW OR SLUSH", "ICE"
])
crash_type = st.selectbox("Crash Type", [
    "REAR END", "ANGLE", "SIDESWIPE SAME DIRECTION", "FIXED OBJECT"
])
hour = st.slider("Crash Hour", 0, 23, 12)
day = st.slider("Day of Week", 1, 7, 3)
month = st.slider("Month", 1, 12, 6)

st.divider()

# -----------------------------
# PREDICTION
# -----------------------------

if st.button("Predict Severity"):

    new_data = {
        "weather_condition": weather,
        "lighting_condition": lighting,
        "roadway_surface_cond": road_surface,
        "first_crash_type": crash_type,
        "crash_hour": hour,
        "crash_day_of_week": day,
        "crash_month": month
    }

    input_df = pd.DataFrame([new_data])
    input_encoded = pd.get_dummies(input_df)
    input_encoded = input_encoded.reindex(columns=model_columns, fill_value=0)

    probs = model.predict_proba(input_encoded)

    prob_results = {}

    for i, label in enumerate(severity_labels):
        prob_results[label.replace("most_severe_injury_", "")] = probs[i][0][1]

    predicted_severity = max(prob_results, key=prob_results.get)
    confidence = prob_results[predicted_severity] * 100

    st.markdown(f"""
    <div class="hero-box">
    🚨 {predicted_severity}
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <p class="confidence">
    Confidence Level: {round(confidence,2)}%
    </p>
    """, unsafe_allow_html=True)

    st.subheader("Severity Probability Breakdown")

    for label, prob in prob_results.items():

        st.write(f"**{label}** → {round(prob*100,2)}%")

        st.progress(prob)
