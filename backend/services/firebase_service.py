import streamlit as st
import firebase_admin

from firebase_admin import credentials
from firebase_admin import firestore


# ---------------- FIREBASE SERVICE ----------------

class FirebaseService:

    def __init__(self):

        if not firebase_admin._apps:

            cred = credentials.Certificate(
                "firebase_key.json"
            )

            firebase_admin.initialize_app(cred)

        self.db = firestore.client()

    def save(self, data):

        self.db.collection(
            "classroom"
        ).add(data)


# ---------------- PAGE SETTINGS ----------------

st.set_page_config(
    page_title="Firebase Service",
    page_icon="🔥"
)


# ---------------- TITLE ----------------

st.title("🔥 Firebase Service")


# ---------------- INPUTS ----------------

attention = st.slider(
    "Attention Level",
    0,
    100,
    80
)

emotion = st.selectbox(
    "Emotion",
    ["happy", "sad", "neutral"]
)

engagement = st.slider(
    "Engagement Level",
    0,
    100,
    70
)


# ---------------- SAVE BUTTON ----------------

if st.button("Save to Firebase"):

    try:

        service = FirebaseService()

        data = {
            "attention": attention,
            "emotion": emotion,
            "engagement": engagement
        }

        service.save(data)

        st.success("Data Saved Successfully")

    except Exception as e:

        st.error(f"Error: {e}")


# ---------------- FOOTER ----------------

st.write("Firebase service is running successfully.")