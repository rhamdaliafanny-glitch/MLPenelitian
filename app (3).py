import streamlit as st
import pandas as pd
import pickle

# Set page config
st.set_page_config(page_title="WBM Dashboard", layout="centered")

st.title("🛢️ Dashboard Prediksi Water Based Mud (WBM)")
st.write("Gunakan aplikasi ini untuk memprediksi properti rheologi fluida pemboran.")

# Fungsi load model
@st.cache_resource
def load_model():
    with open('best_rf_model.pkl', 'rb') as f:
        return pickle.load(f)

try:
    model = load_model()
except FileNotFoundError:
    st.error("Model 'best_rf_model.pkl' tidak ditemukan! Pastikan file model ada di direktori yang sama.")
    st.stop()

# Sidebar untuk Input User
st.sidebar.header("Parameter Input")
feet_features = ['MW, In (SG)', 'Temp, In (°F)', 'FV, In (sec)', 'Solids (%)', 'pH', 'Bent. (Ppb)']

mw = st.sidebar.number_input("MW, In (SG)", min_value=0.0, value=1.2, step=0.01)
temp = st.sidebar.number_input("Temp, In (°F)", min_value=0.0, value=120.0, step=1.0)
fv = st.sidebar.number_input("FV, In (sec)", min_value=0.0, value=50.0, step=1.0)
solids = st.sidebar.number_input("Solids (%)", min_value=0.0, value=10.0, step=0.1)
ph = st.sidebar.number_input("pH", min_value=0.0, max_value=14.0, value=10.0, step=0.1)
bent = st.sidebar.number_input("Bent. (Ppb)", min_value=0.0, value=5.0, step=0.1)

# Tombol Prediksi
if st.button("Prediksi Hasil"):
    input_df = pd.DataFrame([[mw, temp, fv, solids, ph, bent]], columns=feet_features)
    pred = model.predict(input_df)[0]
    
    st.subheader("🎯 Hasil Prediksi")
    col1, col2 = st.columns(2)
    
    with col1:
        st.info(f"**PV (cps):** {pred[0]:.2f}")
        st.info(f"**YP (lb/100ft²):** {pred[1]:.2f}")
        
    with col2:
        st.success(f"**Gels 10' (lb/100ft²):** {pred[2]:.2f}")
        st.success(f"**Gels 10'' (lb/100ft²):** {pred[3]:.2f}")
