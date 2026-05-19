import streamlit as st
import sys
import os

# Add root path so reports.py can be imported
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../")))

import reports

st.title("📊 Analytics Dashboard")

data = reports.get_report()

st.metric("👥 Students", data["students"])
st.metric("🎯 Avg Attention", data["avg_attention"])
st.metric("😊 Emotion", data["dominant_emotion"])

st.divider()
st.json(data)