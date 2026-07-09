import streamlit as st
import os

st.set_page_config(page_title="Practical 10", layout="wide")

st.title("📊 Practical 10 - Visual EDA Outputs")
plots_folder = "../05_outputs/plots"

charts = [
    ("Histogram of Sales", "histogram_sales.png"),
    ("Box Plot", "boxplot_sales.png"),
    ("Bar Chart", "bar_category_sales.png"),
    ("Monthly Sales Trend", "monthly_sales_trend.png"),
    ("Scatter Plot", "scatter_sales.png"),
    ("Correlation Heatmap", "correlation_heatmap.png"),
    ("Missing Values", "missing_values.png"),
    ("Segment Sales", "segment_sales.png")
]

for title, filename in charts:
    st.subheader(title)

    image_path = os.path.join(plots_folder, filename)

    if os.path.exists(image_path):
        st.image(image_path, use_container_width=True)
    else:
        st.error(f"{filename} not found.")