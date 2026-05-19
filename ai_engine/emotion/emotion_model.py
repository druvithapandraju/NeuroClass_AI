import streamlit as st
import cv2
from deepface import DeepFace
import tempfile


# ================= EMOTION MODEL =================

class EmotionModel:

    def detect_emotion(self, frame):

        result = DeepFace.analyze(
            frame,
            actions=['emotion'],
            enforce_detection=False
        )

        emotion = result[0]['dominant_emotion']

        scores = result[0]['emotion']

        return emotion, scores


# ================= PAGE CONFIG =================

st.set_page_config(
    page_title="Emotion Model",
    page_icon="😊"
)


# ================= TITLE =================

st.title("😊 Emotion Detection Model")


# ================= FILE UPLOAD =================

uploaded_file = st.file_uploader(
    "Upload Face Image",
    type=["jpg", "jpeg", "png"]
)


# ================= PROCESS IMAGE =================

if uploaded_file is not None:

    try:

        # Save uploaded image temporarily
        temp_file = tempfile.NamedTemporaryFile(delete=False)

        temp_file.write(uploaded_file.read())

        # Read image
        frame = cv2.imread(temp_file.name)

        # Create model object
        model = EmotionModel()

        # Detect emotion
        emotion, scores = model.detect_emotion(frame)

        # Convert image to RGB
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

        # ================= RESULT =================

        st.subheader("Detected Emotion")

        if emotion == "happy":

            st.success(f"😊 Emotion: {emotion}")

        elif emotion == "sad":

            st.error(f"😢 Emotion: {emotion}")

        elif emotion == "angry":

            st.warning(f"😠 Emotion: {emotion}")

        else:

            st.info(f"Emotion: {emotion}")

        # ================= SCORES =================

        st.subheader("Emotion Confidence Scores")

        st.bar_chart(scores)

    except Exception as e:

        st.error(f"Error: {e}")


# ================= FOOTER =================

st.write("Emotion Model is running successfully.")