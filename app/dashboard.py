import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

st.set_page_config(page_title="PredictX AI", layout="wide")
st.title("🏭 PredictX AI")
st.subheader("Industrial Predictive Maintenance Platform")

st.markdown("""
### Key Achievements
| Metric | Value |
|--------|-------|
| Accuracy | 98.85% |
| Precision | 92.45% |
| Recall | 72.06% |
| F1 Score | 80.99% |
| ROC-AUC | 98.69% |
""")

st.success("Dashboard is running successfully!")
