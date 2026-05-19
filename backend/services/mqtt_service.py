import streamlit as st
import paho.mqtt.client as mqtt


# ---------------- MQTT SERVICE ----------------

class MQTTService:

    def __init__(self):

        self.client = mqtt.Client()

        self.client.connect(
            "broker.hivemq.com",
            1883
        )

    def send_alert(self, message):

        self.client.publish(
            "neuroclass/alerts",
            message
        )


# ---------------- PAGE SETTINGS ----------------

st.set_page_config(
    page_title="MQTT Service",
    page_icon="📡"
)


# ---------------- TITLE ----------------

st.title("📡 MQTT Alert Service")


# ---------------- INPUT ----------------

message = st.text_input(
    "Enter Alert Message"
)


# ---------------- BUTTON ----------------

if st.button("Send Alert"):

    try:

        service = MQTTService()

        service.send_alert(message)

        st.success("Alert Sent Successfully")

    except Exception as e:

        st.error(f"Error: {e}")


# ---------------- FOOTER ----------------

st.write("MQTT service is running successfully.")