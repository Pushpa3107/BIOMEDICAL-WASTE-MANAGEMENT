import streamlit as st
import pandas as pd
import base64
from pathlib import Path

from data_loader import load_data


st.set_page_config(
    page_title="BMW Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

# PAGE HEADER

st.title("📊 Biomedical Waste Analytics Dashboard")

st.write(
    "Explore biomedical waste generation and treatment "
    "performance across Indian states and Union Territories."
)

st.markdown("---")

# DASHBOARD OVERVIEW

st.header("Dashboard Overview")

col1, col2 = st.columns(2)

with col1:
    st.info(
        "**Waste Generation Analysis**\n\n"
        "Explore state-wise and year-wise biomedical waste generation."
    )

with col2:
    st.info(
        "**Treatment Performance**\n\n"
        "Understand waste treatment, treatment gaps and efficiency."
    )

st.markdown("---")

# LOAD DATASET

st.header("Biomedical Waste Dataset")

df = load_data()

if df is not None:

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Total Records", f"{len(df):,}")

    with col2:
        st.metric("Total Columns", len(df.columns))

    st.success("Biomedical waste dataset loaded successfully.")

    with st.expander("Preview Dataset"):
        st.dataframe(
            df.head(10),
            use_container_width=True
        )

else:
    st.error("Unable to load the biomedical waste dataset.")

st.markdown("---")

# POWER BI DASHBOARD PDF

st.header("📊 Power BI Analytics Dashboard")

st.write(
    "Explore the existing Power BI report containing "
    "biomedical waste generation, treatment performance, "
    "state-wise analysis and hospital-related indicators."
)

pdf_path = Path("assets/biomedical_dashboard.pdf")

if pdf_path.exists():

    with open(pdf_path, "rb") as pdf_file:
        pdf_bytes = pdf_file.read()

    base64_pdf = base64.b64encode(pdf_bytes).decode("utf-8")

    pdf_display = f"""
        <iframe
            src="data:application/pdf;base64,{base64_pdf}"
            width="100%"
            height="850"
            type="application/pdf"
            style="border: 1px solid #cccccc; border-radius: 10px;">
        </iframe>
    """

    st.markdown(pdf_display, unsafe_allow_html=True)

    st.download_button(
        label="📥 Download Power BI Dashboard PDF",
        data=pdf_bytes,
        file_name="Biomedical_Waste_Dashboard.pdf",
        mime="application/pdf"
    )

else:
    st.error(
        "Dashboard PDF not found. "
        "Please check assets/biomedical_dashboard.pdf."
    )

st.markdown("---")

st.caption(
    "Biomedical Waste Intelligence | Data Analytics and "
    "Machine Learning Academic Project"
)