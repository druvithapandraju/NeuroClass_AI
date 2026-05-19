import streamlit as st
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../")))

import reports as backend

st.title("📑 Reports Page")

data = backend.get_report()

st.subheader("Summary Report")

st.write("👥 Students:", data["students"])
st.write("🎯 Attention:", data["avg_attention"])
st.write("😊 Emotion:", data["dominant_emotion"])

st.json(data)