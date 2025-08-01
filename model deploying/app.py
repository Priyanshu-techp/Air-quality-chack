import streamlit as st
import pandas as pd
import joblib

model, feature_order = joblib.load('model deploying/model.pkl') 

st.set_page_config(page_title="Air Quality Prediction", layout="wide")
st.title("Air Quality Prediction App")
st.write("Please input the environmental parameters below:")

def user_input():
    pm25 = st.slider('PM2.5 (ug/m3)', 0, 500, 30)
    pm10 = st.slider('PM10 (ug/m3)', 0, 600, 50)
    no = st.slider('NO (ug/m3)', 0, 200, 20)
    no2 = st.slider('NO2 (ug/m3)', 0, 200, 40)
    nox = st.slider('NOx (ppb)', 0, 300, 40)
    nh3 = st.slider('NH3 (ug/m3)', 0, 1000, 200)
    so2 = st.slider('SO2 (ug/m3)', 0, 150, 40)
    co = st.slider('CO (mg/m3)', 0.0, 10.0, 0.5)
    ozone = st.slider('Ozone (ug/m3)', 0, 300, 50)
    benzene = st.slider('Benzene (ug/m3)', 0.0, 50.0, 2.0)
    toluene = st.slider('Toluene (ug/m3)', 0.0, 500.0, 50.0)
    xylene = st.slider('Xylene (ug/m3)', 0.0, 500.0, 50.0)
    temp = st.slider('Temp (°C)', -10, 50, 25)
    rh = st.slider('RH (%)', 0, 100, 60)
    ws = st.slider('WS (m/s)', 0.0, 20.0, 1.0)
    wd = st.slider('WD (deg)', 0, 360, 180)
    sr = st.slider('SR (W/m²)', 0, 1200, 400)
    vws = st.slider('VWS (m/s)', 0.0, 20.0, 1.0)
    rf = st.slider('RF (mm)', 0.0, 100.0, 0.0)
    at = st.slider('AT (°C)', -10, 50, 25)

    data = {
        'PM2.5 (ug/m3)': pm25,
        'PM10 (ug/m3)': pm10,
        'NO (ug/m3)': no,
        'NO2 (ug/m3)': no2,
        'NOx (ppb)': nox,
        'NH3 (ug/m3)': nh3,
        'SO2 (ug/m3)': so2,
        'CO (mg/m3)': co,
        'Ozone (ug/m3)': ozone,
        'Benzene (ug/m3)': benzene,
        'Toluene (ug/m3)': toluene,
        'Xylene (ug/m3)': xylene,
        'Temp (degree C)': temp,
        'RH (%)': rh,
        'WS (m/s)': ws,
        'WD (deg)': wd,
        'SR (W/mt2)': sr,
        'VWS (m/s)': vws,
        'RF (mm)': rf,
        'AT (degree C)': at
    }
    return pd.DataFrame([data])

input_df = user_input()

if st.button("Predict Air Quality"):
    st.subheader("User Input Parameters")
    st.dataframe(input_df)

    input_df = input_df.reindex(columns=feature_order)

    prediction = model.predict(input_df)[0]

    results = {
        0: ("Very good air quality",  "green"),
        1: ("Good air quality",  "lightgreen"),
        2: ("Decent air quality",  "orange"),
        3: ("Bad air quality", "red"),
        4: ("Very Bad air quality", "darkred")
    }

    message, color = results.get(prediction, ("Unknown", "gray"))
    st.markdown(f"<h3 style='color:{color};'>Prediction: {message}</h3>", unsafe_allow_html=True)

# Run with:
# streamlit run "Model deploying/app.py"