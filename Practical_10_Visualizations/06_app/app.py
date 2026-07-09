import streamlit as st
import pandas as pd

st.title("EDA Automation App")

uploaded = st.file_uploader("Upload CSV", type="csv")

if uploaded:

    df = pd.read_csv(uploaded)

    st.subheader("Dataset Shape")
    st.write(df.shape)

    st.subheader("Columns")
    st.write(df.columns.tolist())

    st.subheader("Data Types")
    st.write(df.dtypes)

    st.subheader("Missing Values")
    st.write(df.isna().sum())

    st.subheader("Numeric Summary")
    st.write(df.describe())

    st.subheader("Sales Histogram")

    if "Sales" in df.columns:
        st.bar_chart(df["Sales"])