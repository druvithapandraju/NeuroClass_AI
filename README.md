# NeuroClass AI

AI-Powered Smart Classroom using Emotion AI,
Attention Tracking, MQTT, FastAPI,
Streamlit and Wokwi.

---

# Features

- Emotion Detection
- Attention Monitoring
- AI Teacher Suggestions
- Real-Time Dashboard
- MQTT Alerts
- IoT Automation
- Firebase Analytics
- Classroom Heatmaps

---

# Architecture

Camera
→ AI Engine
→ Backend API
→ Dashboard
→ MQTT
→ ESP32 Simulation

---

# Tech Stack

- Python
- FastAPI
- Streamlit
- OpenCV
- DeepFace
- MQTT
- Firebase
- Wokwi

---

# Installation

```bash
pip install -r requirements.txt
```

---

# Run Backend

```bash
uvicorn backend.main:app --reload
```

---

# Run Dashboard

```bash
streamlit run dashboard/app.py
```

---

# Run Emotion Detection

```bash
python ai-engine/emotion/emotion_detector.py
```

---

# Future Improvements

- YOLOv8 Student Detection
- Whisper AI Voice Analysis
- GPT-4 Classroom Insights
- Mobile Dashboard
- Multi-Classroom Support
- AI Attendance System

---

# License

MIT