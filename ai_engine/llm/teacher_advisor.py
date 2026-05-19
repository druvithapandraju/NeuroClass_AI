import streamlit as st


# ================= TEACHER ADVISOR =================

class TeacherAdvisor:

    def get_feedback(self, attention, emotion):

        feedback = []

        # Attention analysis
        if attention < 50:

            feedback.append(
                "Students are losing focus. Try interactive activities."
            )

        else:

            feedback.append(
                "Students are attentive and focused."
            )

        # Emotion analysis
        if emotion == "sad":

            feedback.append(
                "Classroom energy is low. Encourage participation."
            )

        elif emotion == "happy":

            feedback.append(
                "Students seem engaged and positive."
            )

        elif emotion == "neutral":

            feedback.append(
                "Classroom mood is stable."
            )

        return feedback


# ================= PAGE CONFIG =================

st.set_page_config(
    page_title="Teacher Advisor",
    page_icon="👩‍🏫"
)


# ================= TITLE =================

st.title("👩‍🏫 AI Teacher Advisor")


# ================= INPUTS =================

attention = st.slider(
    "Student Attention Level",
    0,
    100,
    40
)

emotion = st.selectbox(
    "Select Student Emotion",
    ["happy", "sad", "neutral"]
)


# ================= BUTTON =================

if st.button("Generate Feedback"):

    advisor = TeacherAdvisor()

    result = advisor.get_feedback(
        attention,
        emotion
    )

    st.subheader("Teacher Feedback")

    for item in result:

        st.success(item)


# ================= FOOTER =================

st.write("Teacher Advisor system is running successfully.")