import streamlit as st

st.title("🧪 Calorimetry Lab Calculator")

mat_name = st.text_input("Material Name", "Steel")
m_sample = st.number_input("Sample Mass (g)", min_value=0.1, value=65.0)
m_water = st.number_input("Water Mass (g)", min_value=0.1, value=120.0)
ts = st.number_input("Initial Sample Temp (°C)", value=99.5)
tw = st.number_input("Initial Water Temp (°C)", value=22.0)
tf = st.number_input("Equilibrium Temp (°C)", value=26.8)

if st.button("Calculate Specific Heat"):
    if tf <= tw or ts <= tf:
        st.error("Invalid temperatures! Check your readings.")
    else:
        q_gained = (m_water * 4.184 * (tf - tw)) + (10.0 * (tf - tw))
        c_exp = q_gained / (m_sample * (ts - tf))
        st.success(f"Experimental Specific Heat: **{c_exp:.4f} J/(g·°C)**")
