import streamlit as st
import sys
import os
import time

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../")))

import reports

st.title("🔴 Live Classroom Monitor")

placeholder = st.empty()

while True:
    data = reports.get_live_status()

    with placeholder.container():
        st.metric("🎯 Attention", data["attention"])
        st.metric("😊 Emotion", data["emotion"])
        st.progress(data["attention"] / 100)

    time.sleep(2)