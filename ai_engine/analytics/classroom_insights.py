import streamlit as st


# ---------------- CLASSROOM INSIGHTS ----------------

class ClassroomInsights:

    def generate(self, attention, emotion):

        insights = []

        if attention < 50:
            insights.append("Students are losing focus")

        else:
            insights.append("Students are attentive")

        if emotion.lower() == "sad":
            insights.append("Classroom energy is low")

        elif emotion.lower() == "happy":
            insights.append("Students are actively engaged")

        else:
            insights.append("Neutral classroom mood")

        return insights


# ---------------- PAGE SETTINGS ----------------

st.set_page_config(
    page_title="Classroom Insights",
    page_icon="📘"
)


# ---------------- TITLE ----------------

st.title("📘 Classroom Insights System")


# ---------------- INPUTS ----------------

attention = st.slider(
    "Attention Level",
    0,
    100,
    90
)

emotion = st.selectbox(
    "Select Emotion",
    ["happy", "sad", "neutral"]
)


# ---------------- GENERATE INSIGHTS ----------------

if st.button("Generate Insights"):

    obj = ClassroomInsights()

    result = obj.generate(
        attention,
        emotion
    )

    st.subheader("Classroom Insights")

    for item in result:
        st.write(f"✅ {item}")


# ---------------- FOOTER ----------------

st.write("Insight generation completed successfully.")