import streamlit as st

st.title("🌱 AI Irrigation Assistant")

st.subheader("Enter Environmental Data")

soil_moisture = st.slider("Soil Moisture (%)", 0, 100, 50)
temperature = st.slider("Temperature (°C)", 10, 45, 25)
humidity = st.slider("Humidity (%)", 0, 100, 50)

st.subheader("Irrigation Decision")

if soil_moisture < 40:
    st.success("💧 Irrigation Needed: Pump ON")
else:
    st.info("✅ Soil Moisture Sufficient: Pump OFF")

st.subheader("System Info")
st.write("This system uses a multi-agent approach for smart irrigation.")