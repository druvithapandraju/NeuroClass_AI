import streamlit as st


def show_success(message):
    st.success(message)


def show_error(message):
    st.error(message)


def show_warning(message):
    st.warning(message)


def show_info(message):
    st.info(message)


# ---------------- STREAMLIT UI ----------------

st.title("Alerts Demo")

show_success("Login Successful")

show_error("Invalid Username or Password")

show_warning("Low Battery Warning")

show_info("System is Running Properly")