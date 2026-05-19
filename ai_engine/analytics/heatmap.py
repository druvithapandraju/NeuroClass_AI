import streamlit as st
import pandas as pd


# ---------------- HEATMAP CLASS ----------------

class Heatmap:

    def generate(self, attention):

        heat = []

        for i in range(1, 6):

            value = attention * i / 5
            heat.append(value)

        return heat


# ---------------- PAGE SETTINGS ----------------

st.set_page_config(
    page_title="Classroom Heatmap",
    page_icon="🔥"
)


# ---------------- TITLE ----------------

st.title("🔥 Classroom Heatmap")


# ---------------- INPUT ----------------

attention = st.slider(
    "Attention Level",
    0,
    100,
    80
)


# ---------------- BUTTON ----------------

if st.button("Generate Heatmap"):

    obj = Heatmap()

    result = obj.generate(attention)

    st.subheader("Heatmap Values")

    st.write(result)

    # Create dataframe
    df = pd.DataFrame({
        "Zone": ["Zone 1", "Zone 2", "Zone 3", "Zone 4", "Zone 5"],
        "Attention": result
    })

    st.subheader("Heatmap Table")

    st.dataframe(df)

    st.subheader("Heatmap Chart")

    st.bar_chart(df.set_index("Zone"))


# ---------------- FOOTER ----------------

st.write("Heatmap generation completed successfully.")