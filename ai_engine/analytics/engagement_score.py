import streamlit as st


# ---------------- ENGAGEMENT SCORE ----------------

class EngagementScore:

    def calculate(self, attention, emotion):

        score = attention

        if emotion.lower() == "happy":
            score += 10

        elif emotion.lower() == "sad":
            score -= 10

        score = max(0, min(score, 100))

        return score


# ---------------- PAGE SETTINGS ----------------

st.set_page_config(
    page_title="Engagement Score",
    page_icon="📈"
)


# ---------------- TITLE ----------------

st.title("📈 Student Engagement Score")


# ---------------- INPUTS ----------------

attention = st.slider(
    "Attention Level",
    0,
    100,
    85
)

emotion = st.selectbox(
    "Select Emotion",
    ["happy", "sad", "neutral"]
)


# ---------------- BUTTON ----------------

if st.button("Calculate Score"):

    obj = EngagementScore()

    result = obj.calculate(
        attention,
        emotion
    )

    st.subheader("Engagement Score")

    st.progress(result / 100)

    st.success(f"Score: {result}")


# ---------------- FOOTER ----------------

st.write("Engagement analysis completed successfully.")