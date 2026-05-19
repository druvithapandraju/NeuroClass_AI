import streamlit as st


# ---------------- PAGE TITLE ----------------

st.set_page_config(
    page_title="NeuroClass AI",
    page_icon="🧠",
    layout="centered"
)

st.title("🧠 NeuroClass AI")

st.success("NeuroClass AI App Running Successfully")


# ---------------- HOME SECTION ----------------

st.header("Home")

st.write("Welcome to NeuroClass AI")


# ---------------- HEALTH SECTION ----------------

st.header("Health Status")

status = {
    "status": "success"
}

st.json(status)


# ---------------- BUTTON ----------------

if st.button("Check Server"):
    st.success("Server is Running Properly")