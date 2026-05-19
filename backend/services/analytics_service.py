import streamlit as st


# ---------------- ANALYTICS SERVICE ----------------

class AnalyticsService:

    def calculate_engagement(
        self,
        attention,
        emotion
    ):

        score = 0

        if attention > 70:
            score += 50

        if emotion == "happy":
            score += 50

        return score


# ---------------- PAGE SETTINGS ----------------

st.set_page_config(
    page_title="Analytics Service",
    page_icon="📊"
)


# ---------------- TITLE ----------------

st.title("📊 Analytics Service")


# ---------------- INPUTS ----------------

attention = st.slider(
    "Attention Level",
    0,
    100,
    75
)

emotion = st.selectbox(
    "Select Emotion",
    ["happy", "sad", "neutral", "angry"]
)


# ---------------- SERVICE OBJECT ----------------

service = AnalyticsService()


# ---------------- BUTTON ----------------

if st.button("Calculate Engagement"):

    result = service.calculate_engagement(
        attention,
        emotion
    )

    st.success(f"Engagement Score: {result}")


# ---------------- FOOTER ----------------

st.write("Analytics service is running successfully.")