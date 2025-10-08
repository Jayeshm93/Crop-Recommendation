import streamlit as st
from server.util import crop_recommendation

# Streamlit UI
st.set_page_config(page_title="Crop Recommendation", layout="centered")
st.markdown(
    "<h1 style='font-size:36px; text-align:center;'>🌾 Crop Recommendation</h1>",
    unsafe_allow_html=True
)

st.write("Enter your field's details to get the best crop recommendation:")

# Input fields
col1, col2, col3 = st.columns(3)
with col1:
    nitrogen = st.number_input("N (ppa)", min_value=0, value=90, step=1)
    potassium = st.number_input("K (ppa)", min_value=0, value=43, step=1)
with col2:
    phosphorus = st.number_input("P (ppa)", min_value=0, value=42, step=1)
    temp = st.number_input("Temperature (°C)", min_value=-10.0, value=25.0, step=0.1)
with col3:
    humidity = st.number_input("Humidity (RH %)", min_value=0.0, max_value=100.0, value=80.0, step=0.1)
    ph = st.number_input("Soil pH", min_value=0.0, max_value=14.0, value=6.5, step=0.1)

rainfall = st.number_input("Rainfall (mm)", min_value=0.0, value=200.0, step=0.1)

# Predict button
if st.button("Recommend Crop"):
    # Call your model function
    recommended_crop = crop_recommendation(
        n=nitrogen,
        p=phosphorus,
        k=potassium,
        temp=temp,
        humidity=humidity,
        ph=ph,
        rainfall=rainfall,
    )
    st.success(f"🌱 Recommended Crop: **{recommended_crop}**")
