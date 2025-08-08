import streamlit as st
import requests

# 🎯 App Title
st.set_page_config(page_title="Digital Health Intelligence", page_icon="🩺")
st.title("🩺 Digital Health Intelligence Platform")
st.markdown("Predict health risk scores based on age, BMI, and blood pressure.")

# 📥 Input Fields
age = st.number_input("Age", min_value=0, max_value=120, value=30)
bmi = st.number_input("BMI", min_value=10.0, max_value=50.0, value=22.5)
bp = st.number_input("Blood Pressure", min_value=80.0, max_value=200.0, value=120.0)

# 🚀 Predict Button
if st.button("Predict Risk Score"):
    payload = {
        "age": age,
        "bmi": bmi,
        "blood_pressure": bp
    }

    try:
        # 🔗 Send request to FastAPI backend
        response = requests.post("http://127.0.0.1:8000/predict", json=payload)
        result = response.json()

        # ✅ Display prediction
        if "prediction" in result:
            score = float(result["prediction"])
            st.success(f"✅ Predicted Risk Score: **{score:.2f}**")
            st.progress(min(score, 1.0))  # Optional: show progress bar
        elif "error" in result:
            st.error(f"❌ {result['error']}")
        else:
            st.warning("⚠️ Unexpected response format.")
    except requests.exceptions.ConnectionError:
        st.error("❌ Could not connect to backend. Is FastAPI running?")
    except Exception as e:
        st.error(f"❌ Request failed: {e}")