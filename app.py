
import streamlit as st
import pandas as pd
import pickle
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "student_model.pkl"

# Page configuration
st.set_page_config(
    page_title="StudentIQ",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 StudentIQ")
st.subheader("AI-Based Student Performance Prediction System")

st.write(
    "Predict student academic performance using Machine Learning."
)

st.divider()

# Check model availability
if not MODEL_PATH.exists():
    st.error(
        "Trained model not found. "
        "Please train the model before using this application."
    )
    st.stop()

# Load trained model
try:
    with open(MODEL_PATH, "rb") as file:
        model = pickle.load(file)
except Exception as error:
    st.error(f"Unable to load model: {error}")
    st.stop()

st.subheader("Enter Student Details")

name = st.text_input("Student Name")

col1, col2 = st.columns(2)

with col1:
    study_hours = st.number_input(
        "Daily Study Hours",
        min_value=0.0,
        max_value=24.0,
        value=4.0
    )

    attendance = st.number_input(
        "Attendance (%)",
        min_value=0.0,
        max_value=100.0,
        value=75.0
    )

with col2:
    previous_score = st.number_input(
        "Previous Exam Score",
        min_value=0.0,
        max_value=100.0,
        value=60.0
    )

    sleep_hours = st.number_input(
        "Daily Sleep Hours",
        min_value=0.0,
        max_value=24.0,
        value=8.0
    )

if st.button("Predict Performance", type="primary"):

    if not name.strip():
        st.error("Please enter student name.")

    else:
        input_data = pd.DataFrame([{
            "study_hours": study_hours,
            "attendance": attendance,
            "previous_score": previous_score,
            "sleep_hours": sleep_hours
        }])

        try:
            prediction = float(model.predict(input_data)[0])
            prediction = max(0.0, min(100.0, prediction))

            st.divider()
            st.subheader("Prediction Result")

            st.metric(
                "Predicted Final Score",
                f"{prediction:.1f}/100"
            )

            if prediction >= 75:
                st.success("Excellent Performance! 🌟")

            elif prediction >= 50:
                st.info("Average Performance. Keep Improving! 👍")

            else:
                st.warning("Needs Improvement. Work Hard! 💪")

            st.write(f"Student Name: **{name.strip()}**")
            st.progress(int(prediction))

            st.caption(
                "Prediction is an estimate, not a guaranteed exam result."
            )

        except Exception as error:
            st.error(f"Prediction failed: {error}")
