import streamlit as st
import plotly.express as px
import pandas as pd


def attention_chart(values):

    df = pd.DataFrame({
        "Attention": values
    })

    fig = px.line(
        df,
        y="Attention"
    )

    return fig


# ---------------- STREAMLIT UI ----------------

st.title("Attention Chart")

sample_values = [10, 20, 15, 30, 25]

fig = attention_chart(sample_values)

st.plotly_chart(fig, use_container_width=True)