"""Entry point for the AnalystIQ Streamlit application."""

import streamlit as st

st.set_page_config(
    page_title="AnalystIQ",
    layout="wide",
)

st.title("AnalystIQ")
st.subheader("Your AI Data Analyst Copilot")

st.write(
    "Welcome to AnalystIQ. This workspace provides the foundational structure "
    "for building a modular, human-in-the-loop data analysis copilot."
)

st.info("Development Status: Milestone 0 — Project Setup")
