import streamlit as st
import pandas as pd
import joblib

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(page_title="Sleep Health AI", layout="wide", page_icon="🌙")

# =========================
# LOAD MODELS
# =========================
quality_model = joblib.load("Sleep_quality_model.pkl")
disorder_model = joblib.load("Sleep_disorder_model.pkl")


# =========================
# RECOMMENDATION ENGINE
# =========================
def generate_recommendations(data, quality, disorder):
    tips = []

    if data["Sleep Duration"].values[0] < 6:
        tips.append("🕒 Increase your sleep time (aim for 7–9 hours).")

    if data["Stress Level"].values[0] > 6:
        tips.append("😟 Reduce stress via meditation or breathing exercises.")

    if data["Daily Steps"].values[0] < 5000:
        tips.append("🚶 Increase daily movement (7k–10k steps ideal).")

    if data["Physical Activity Level"].values[0] < 40:
        tips.append("🏃 Add regular exercise to your routine.")

    if data["Heart Rate"].values[0] > 90:
        tips.append("❤️ Reduce caffeine and improve cardio fitness.")

    if data["BMI Category"].values[0] in ["Overweight", "Obese"]:
        tips.append("⚖️ Focus on diet control and physical activity.")

    if quality < 6:
        tips.append("🛌 Maintain regular bedtime and reduce screen time.")

    if disorder == 1:
        tips.append("⚠️ Medical consultation recommended.")

    return tips


# =========================
# HEADER
# =========================
st.markdown("""
<h1 style='text-align:center;color:#5C6BC0;'>🌙 Sleep Health AI Assistant</h1>
<p style='text-align:center;'>Predict your sleep quality and disorder risk using Machine Learning.</p>
""", unsafe_allow_html=True)


# =========================
# LAYOUT
# =========================
left, right = st.columns([1.2, 1])

# =========================
# USER INPUTS
# =========================
with left:
    st.subheader("📝 Enter Your Information")

    gender = st.selectbox("Gender", ["Male", "Female"])
    age = st.slider("Age", 10, 100, 25)
    occupation = st.selectbox("Occupation", 
        ["Doctor", "Engineer", "Nurse", "Teacher", "Lawyer", "Artist", "Scientist", "Manager", "Sales Representative"]
    )
    sleep_duration = st.slider("Sleep Duration (hours)", 3.0, 10.0, 7.0)
    activity = st.slider("Physical Activity Level", 0, 100, 50)
    stress = st.slider("Stress Level", 0, 10, 5)
    bmi = st.selectbox("BMI Category", ["Underweight", "Normal", "Overweight", "Obese"])
    heart = st.number_input("Heart Rate", 40, 130, 75)
    steps = st.number_input("Daily Steps", 0, 20000, 6000)

    col1, col2 = st.columns(2)
    with col1:
        systolic = st.number_input("Systolic BP", 90, 180, 120)
    with col2:
        diastolic = st.number_input("Diastolic BP", 60, 130, 80)


# =========================
# INPUT DATAFRAME
# =========================
base_input = pd.DataFrame([[gender, age, occupation, sleep_duration, activity,
                            stress, bmi, heart, steps, systolic, diastolic]],
                          columns=['Gender', 'Age', 'Occupation', 'Sleep Duration',
                                   'Physical Activity Level', 'Stress Level',
                                   'BMI Category', 'Heart Rate', 'Daily Steps',
                                   'Systolic', 'Diastolic'])

# =========================
# PREDICT BUTTON
# =========================
with right:
    st.subheader("📊 Prediction Results")

    if st.button("🔮 Predict Sleep Health", use_container_width=True):

        # Predict Sleep Quality
        quality = round(quality_model.predict(base_input)[0], 2)

        # Predict Disorder
        disorder_input = base_input.copy()
        disorder_input["Quality of Sleep"] = quality
        disorder = disorder_model.predict(disorder_input)[0]

        # =========================
        # DISPLAY RESULTS
        # =========================

        st.markdown("### 🟢 Sleep Quality Score")
        st.progress(int(quality * 10))
        st.metric("Quality Score", quality, "/10")

        if quality >= 8:
            st.success("🌙 Excellent Sleep Health")
        elif quality >= 6:
            st.warning("😐 Moderate Sleep Quality")
        else:
            st.error("😴 Poor Sleep Quality")

        st.divider()

        st.markdown("### ⚠️ Sleep Disorder Prediction")
        if disorder == 0:
            st.success("✅ No Disorder Detected")
        else:
            st.error("⚠️ Disorder Risk Detected")

        # =========================
        # RECOMMENDATIONS
        # =========================
        st.markdown("### 💡 Personal Recommendations")

        tips = generate_recommendations(base_input, quality, disorder)

        if tips:
            for tip in tips:
                st.write("•", tip)
        else:
            st.success("🎉 Your lifestyle looks healthy. Keep it up!")


# =========================
# FOOTER
# =========================
st.markdown("""
<hr>
<p style='text-align:center;color:gray;'>Built with ❤️ using Machine Learning & Streamlit</p>
""", unsafe_allow_html=True)

