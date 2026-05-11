import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# ─────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="PragyanAI Quiz Performance Analytics Platform",
    page_icon="🧠",
    layout="wide"
)

st.markdown("""
<style>
    .weak-topic  { color: #ff4b4b; font-weight: bold; }
    .strong-topic{ color: #09ab3b; font-weight: bold; }
</style>
""", unsafe_allow_html=True)
