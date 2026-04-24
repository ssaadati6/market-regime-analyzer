import streamlit as st
import pandas as pd
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Regime-Aware Market Conditions Analyzer",
    layout="wide"
)

st.title("Regime-Aware Market Conditions Analyzer")

st.write(
    "This app presents the results of the market-regime detection model. "
    "The model identifies market regimes, links them to macroeconomic conditions, "
    "and visualizes equity-bond behavior across regimes."
)

st.header("Regime Summary")

summary = pd.read_csv("market_regime_summary.csv")
st.dataframe(summary, use_container_width=True)

st.header("Monthly Regime Assignments")

assignments = pd.read_csv("market_regime_assignments.csv")
st.dataframe(assignments, use_container_width=True)

st.header("Interactive Market Regime Network")

with open("market_regime_network_d3_interactive.html", "r", encoding="utf-8") as f:
    html_graph = f.read()

components.html(html_graph, height=850, scrolling=True)