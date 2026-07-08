import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("DataForge EDA Automation App")

uploaded_file = st.file_uploader("Upload CSV File", type=["csv"])

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    st.header("Dataset Shape")
    st.write(df.shape)

    st.header("Column Names")
    st.write(df.columns.tolist())

    st.header("Data Types")
    st.write(df.dtypes)

    st.header("Missing Values")
    st.write(df.isnull().sum())

    st.header("Numeric Summary")
    st.write(df.describe())

    if "Sales" in df.columns:

        st.header("Sales Distribution")

        fig, ax = plt.subplots()

        ax.hist(df["Sales"], bins=20)

        st.pyplot(fig)

    if "Category" in df.columns:

        st.header("Category-wise Sales")

        cat = df.groupby("Category")["Sales"].sum()

        fig, ax = plt.subplots()

        cat.plot(kind="bar", ax=ax)

        st.pyplot(fig)

    if "Segment" in df.columns:

        st.header("Segment-wise Sales")

        seg = df.groupby("Segment")["Sales"].sum()

        fig, ax = plt.subplots()

        seg.plot(kind="bar", ax=ax)

        st.pyplot(fig)

    if "Sales" in df.columns:

        st.header("Top 10 Sales")

        st.dataframe(df.sort_values("Sales", ascending=False).head(10))