import streamlit as st
import cv2
import mediapipe as mp
import tempfile


# ---------------- MEDIAPIPE SETUP ----------------

mp_face_mesh = mp.solutions.face_mesh


# ---------------- ATTENTION TRACKER ----------------

class AttentionTracker:

    def __init__(self):

        self.mesh = mp_face_mesh.FaceMesh(
            max_num_faces=1,
            refine_landmarks=True,
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5
        )

    def track(self, frame):

        rgb = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

        results = self.mesh.process(rgb)

        if results.multi_face_landmarks:
            return 90

        return 30


# ---------------- PAGE SETTINGS ----------------

st.set_page_config(
    page_title="Attention Tracker",
    page_icon="👁️"
)


# ---------------- TITLE ----------------

st.title("👁️ AI Attention Tracker")


# ---------------- FILE UPLOAD ----------------

uploaded_file = st.file_uploader(
    "Upload Image",
    type=["jpg", "png", "jpeg"]
)


# ---------------- PROCESS IMAGE ----------------

if uploaded_file is not None:

    # Save temporary image
    temp_file = tempfile.NamedTemporaryFile(delete=False)

    temp_file.write(uploaded_file.read())

    # Read image
    frame = cv2.imread(temp_file.name)

    # Create tracker
    tracker = AttentionTracker()

    # Get score
    score = tracker.track(frame)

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

    # Display score
    st.subheader("Attention Score")

    st.progress(score / 100)

    st.success(f"Attention: {score}")


# ---------------- FOOTER ----------------

st.write("Attention tracking system is running successfully.")