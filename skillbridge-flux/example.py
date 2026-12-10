import streamlit as st
from skillbridge_flux import skillbridge_flux

st.set_page_config(
    page_title="SkillBridge",
    layout="wide"
)

skillbridge_flux("SkillBridge")
