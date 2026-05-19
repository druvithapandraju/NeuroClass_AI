import streamlit as st
from pydantic import BaseModel


# ---------------- PYDANTIC MODEL ----------------

class ClassroomModel(BaseModel):
    attention: int
    emotion: str
    engagement: int


# ---------------- PAGE SETTINGS ----------------

st.set_page_config(
    page_title="Classroom Model",
    page_icon="📚"
)


# ---------------- TITLE ----------------

st.title("📚 Classroom Model")


# ---------------- INPUTS ----------------

attention = st.slider("Attention Level", 0, 100, 70)

emotion = st.selectbox(
    "Emotion",
    ["Happy", "Neutral", "Sad", "Excited"]
)

engagement = st.slider("Engagement Level", 0, 100, 80)


# ---------------- CREATE MODEL ----------------

data = ClassroomModel(
    attention=attention,
    emotion=emotion,
    engagement=engagement
)


# ---------------- DISPLAY OUTPUT ----------------

st.subheader("Student Data")

st.json(data.dict())


# ---------------- BUTTON ----------------

if st.button("Analyze"):
    st.success("Classroom Analysis Completed")