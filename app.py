import streamlit as st
import pandas as pd

st.set_page_config(page_title="DataForge Dashboard", layout="wide")

st.title("📊 DataForge Submission Dashboard")

menu = st.sidebar.radio(
    "Select Practical",
    [
        "Home",
        "Practical 1",
        "Practical 2",
        "Practical 3",
        "Practical 4",
        "Practical 5",
        "Practical 6",
        "Practical 7",
        "Practical 8",
        "Practical 9",
        "Practical 10"
    ]
)

if menu == "Home":
    st.header("Welcome")
    st.write("This dashboard contains all 10 DataForge practicals.")
    st.write("Select a practical from the sidebar.")

elif menu == "Practical 1":
    st.header("Practical 1 - Excel Cleaning")
    st.write("Performed data cleaning using Excel.")
    # st.image("Practical_01_Excel_Cleaning/05_outputs/dashboard.png", use_container_width=True)
    st.info("Dashboard screenshot not available.")
    
elif menu == "Practical 2":
    st.header("Practical 2 - Statistics & Outliers")
    st.write("Summary statistics and outlier detection.")

elif menu == "Practical 3":
    st.header("Practical 3 - Pivot Dashboard")
    st.write("Pivot tables and charts.")

elif menu == "Practical 4":
    st.header("Practical 4 - Power Query ETL")
    st.write("ETL process completed.")

elif menu == "Practical 5":
    st.header("Practical 5 - DAX Modeling")
    st.write("Measures and KPIs created.")

elif menu == "Practical 6":
    st.header("Practical 6 - Executive Dashboard")
    st.write("Power BI Executive Dashboard.")

elif menu == "Practical 7":
    st.header("Practical 7 - Pandas Inspection")
    st.write("Dataset inspection using Pandas.")

elif menu == "Practical 8":
    st.header("Practical 8 - Data Wrangling")
    st.write("Cleaning and feature engineering.")

elif menu == "Practical 9":
    st.header("Practical 9 - Statistical EDA")
    st.write("EDA tables and statistical insights.")

elif menu == "Practical 10":
    st.header("Practical 10 - Visual EDA")

    uploaded = st.file_uploader("Upload CSV", type="csv")

    if uploaded:
        df = pd.read_csv(uploaded)

        st.subheader("Dataset Shape")
        st.write(df.shape)

        st.subheader("Columns")
        st.write(df.columns.tolist())

        st.subheader("Preview")
        st.dataframe(df.head())

        st.subheader("Missing Values")
        st.dataframe(df.isnull().sum())

        st.subheader("Data Types")
        st.dataframe(df.dtypes.astype(str))

        st.subheader("Numeric Summary")
        st.dataframe(df.describe())