import streamlit as st
import cv2
from deepface import DeepFace
import tempfile


# ---------------- PAGE SETTINGS ----------------

st.set_page_config(
    page_title="Emotion Detector",
    page_icon="😊"
)


# ---------------- TITLE ----------------

st.title("😊 AI Emotion Detection System")


# ---------------- FILE UPLOAD ----------------

uploaded_file = st.file_uploader(
    "Upload Face Image",
    type=["jpg", "jpeg", "png"]
)


# ---------------- PROCESS IMAGE ----------------

if uploaded_file is not None:

    try:

        # Save temporary file
        temp_file = tempfile.NamedTemporaryFile(delete=False)

        temp_file.write(uploaded_file.read())

        # Read image
        frame = cv2.imread(temp_file.name)

        # DeepFace analysis
        result = DeepFace.analyze(
            frame,
            actions=['emotion'],
            enforce_detection=False
        )

        emotion = result[0]['dominant_emotion']

        # Convert image for Streamlit
        rgb_image = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

        # Display image
        st.image(
            rgb_image,
            caption="Uploaded Image",
            use_container_width=True
        )

        # Display emotion
        st.subheader("Detected Emotion")

        if emotion == "happy":
            st.success(f"Emotion: {emotion}")

        elif emotion == "sad":
            st.error(f"Emotion: {emotion}")

        else:
            st.info(f"Emotion: {emotion}")

    except Exception as e:

        st.error(f"Error: {e}")


# ---------------- FOOTER ----------------

st.write("Emotion detection system is running successfully.")