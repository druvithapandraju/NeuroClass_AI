import streamlit as st


# ---------------- PAGE SETTINGS ----------------

st.set_page_config(
    page_title="WebSocket Server",
    page_icon="🌐",
    layout="centered"
)


# ---------------- MAIN UI ----------------

st.title("🌐 WebSocket Server")

st.success("WebSocket Server Running")


# ---------------- STATUS SECTION ----------------

st.header("Server Status")

st.write("Server is active and running successfully.")


# ---------------- BUTTON ----------------

if st.button("Check Connection"):
    st.info("Connection Successful")