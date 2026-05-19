import streamlit as st
import cv2
import mediapipe as mp
import numpy as np
import tempfile


# ---------------- MEDIAPIPE SETUP ----------------

mp_face_mesh = mp.solutions.face_mesh

LEFT_EYE = [33, 133]
RIGHT_EYE = [362, 263]


# ---------------- GAZE ESTIMATOR ----------------

class GazeEstimator:

    def __init__(self):

        self.mesh = mp_face_mesh.FaceMesh(
            max_num_faces=1,
            refine_landmarks=True,
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5
        )

    def get_gaze(self, frame):

        rgb = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

        results = self.mesh.process(rgb)

        if not results.multi_face_landmarks:
            return "No Face"

        landmarks = results.multi_face_landmarks[0].landmark

        left_eye_x = np.mean(
            [landmarks[i].x for i in LEFT_EYE]
        )

        right_eye_x = np.mean(
            [landmarks[i].x for i in RIGHT_EYE]
        )

        gaze_ratio = left_eye_x - right_eye_x

        if gaze_ratio > 0.01:
            return "Looking Right"

        elif gaze_ratio < -0.01:
            return "Looking Left"

        else:
            return "Looking Center"


# ---------------- PAGE SETTINGS ----------------

st.set_page_config(
    page_title="Gaze Estimation",
    page_icon="👀"
)


# ---------------- TITLE ----------------

st.title("👀 AI Gaze Estimation System")


# ---------------- FILE UPLOADER ----------------

uploaded_file = st.file_uploader(
    "Upload Face Image",
    type=["jpg", "png", "jpeg"]
)


# ---------------- PROCESS IMAGE ----------------

if uploaded_file is not None:

    temp_file = tempfile.NamedTemporaryFile(delete=False)

    temp_file.write(uploaded_file.read())

    frame = cv2.imread(temp_file.name)

    estimator = GazeEstimator()

    direction = estimator.get_gaze(frame)

    rgb_image = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2RGB
    )

    st.image(
        rgb_image,
        caption="Uploaded Image",
        use_container_width=True
    )

    st.subheader("Gaze Direction")

    if direction == "Looking Left":
        st.warning(direction)

    elif direction == "Looking Right":
        st.warning(direction)

    elif direction == "Looking Center":
        st.success(direction)

    else:
        st.error(direction)


# ---------------- FOOTER ----------------

st.write("Gaze estimation system is running successfully.")