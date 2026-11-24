import streamlit as st

st.set_page_config(
    page_title="About Biomedical Waste Intelligence",
    page_icon="ℹ️",
    layout="wide"
)

# PAGE TITLE

st.title("ℹ️ About Our Project")

st.markdown("---")

# PROJECT INTRODUCTION

st.header("Biomedical Waste Intelligence")

st.subheader(
    "Data-Driven Analysis and Waste Generation Prediction"
)

st.write("""
Biomedical Waste Intelligence is a data analytics and machine
learning project focused on analysing biomedical waste generation
and treatment across Indian states and Union Territories.

The project transforms historical biomedical waste data into
meaningful insights through data analysis, interactive
visualisation and predictive modelling.

It aims to support better understanding and decision-making
in biomedical waste management.
""")

st.markdown("---")

# PROBLEM STATEMENT

st.header("🎯 Problem Statement")

st.write("""
Biomedical waste generation is an important environmental
and public health concern. Understanding how much waste is
generated, how much is treated and where treatment gaps exist
is essential for effective waste management.

Analysing this information across different states and years
can be challenging when dealing with large datasets.

This project addresses the need for a data-driven platform
that helps analyse biomedical waste generation, evaluate
treatment performance and estimate future waste generation.
""")

st.markdown("---")

# PROJECT OBJECTIVES

st.header("🎯 Project Objectives")

objectives = [
    "Analyse biomedical waste generation across Indian states and Union Territories.",
    "Study biomedical waste treatment performance.",
    "Identify gaps between waste generation and treatment.",
    "Understand historical biomedical waste generation trends.",
    "Compare state-wise biomedical waste statistics.",
    "Predict future biomedical waste generation using Machine Learning.",
    "Generate useful insights to support waste management decisions."
]

for objective in objectives:
    st.markdown(f"- {objective}")

st.markdown("---")

# PROPOSED METHODOLOGY

st.header("⚙️ Proposed Methodology")

methodology = [
    (
        "1. Data Collection",
        "Use the historical biomedical waste dataset containing "
        "state-wise information for the available years."
    ),
    (
        "2. Data Preprocessing",
        "Clean and prepare the dataset, convert numerical fields "
        "and handle missing values for analysis."
    ),
    (
        "3. Exploratory Data Analysis",
        "Analyse waste generation, waste treatment, treatment gaps "
        "and treatment ratios across states and years."
    ),
    (
        "4. Data Visualization",
        "Develop interactive charts, comparisons and KPI indicators "
        "using Power BI."
    ),
    (
        "5. Machine Learning Model",
        "Apply a Poisson Generalized Linear Model (Poisson GLM) "
        "to model biomedical waste generation using year and "
        "state information."
    ),
    (
        "6. Model Evaluation",
        "Evaluate the model using Mean Absolute Error (MAE), "
        "Root Mean Squared Error (RMSE) and R-squared."
    ),
    (
        "7. Future Prediction",
        "Generate estimated biomedical waste generation values "
        "for 2024, 2025, 2026 and 2027 across states and "
        "Union Territories."
    ),
    (
        "8. Website Development",
        "Integrate the analysis, predictions and automated "
        "data-based insights into a Streamlit website."
    )
]

for heading, description in methodology:
    st.subheader(heading)
    st.write(description)

st.markdown("---")

# TECHNOLOGIES

st.header("💻 Technologies Used")

col1, col2 = st.columns(2)

with col1:
    st.info("**Python** – Backend programming")
    st.info("**Streamlit** – Website development")
    st.info("**Pandas and NumPy** – Data processing")
    st.info("**Scikit-learn** – Machine Learning")

with col2:
    st.info("**Plotly** – Interactive visualisation")
    st.info("**Power BI** – Data analytics dashboard")
    st.info("**Excel** – Dataset storage and management")

st.markdown("---")

# PROJECT SCOPE
# PROJECT ARCHITECTURE

st.markdown("---")
st.header("🏗️ Project Architecture")

st.write(
    "The following diagram illustrates the workflow "
    "of the Biomedical Waste Intelligence system."
)

st.graphviz_chart("""
digraph {

    graph [rankdir=TB, bgcolor="transparent", nodesep=0.35, ranksep=0.5]

    node [
        shape=box,
        style="rounded,filled",
        fillcolor="#E3F2FD",
        color="#1976D2",
        fontname="Arial",
        fontsize=11,
        margin=0.18
    ]

    edge [color="#607D8B", arrowsize=0.8]

    A [label="Biomedical Waste Dataset\\nExcel File"]
    B [label="Data Preprocessing\\nPython, Pandas, NumPy"]
    C [label="Exploratory Data Analysis\\nGeneration, Treatment, Treatment Gap"]

    D [label="Power BI Dashboard"]
    E [label="Poisson GLM Model\\nScikit-learn"]
    F [label="Model Evaluation\\nMAE, RMSE, R²"]
    G [label="Future Predictions\\n2024–2027"]

    H [label="Streamlit Web Application", fillcolor="#D1EEDB", color="#388E3C"]
    I [label="Waste Prediction"]
    J [label="Smart Insights"]
    K [label="Dashboard"]
    L [label="About Project"]

    A -> B
    B -> C
    C -> D
    C -> E
    E -> F
    F -> G

    D -> H
    C -> H
    G -> H

    H -> I
    H -> J
    H -> K
    H -> L
}
""", use_container_width=True)

st.header("🔍 Project Scope")

st.write("""
This project focuses on historical biomedical waste data
analysis, interactive visualisation and predictive modelling.

It provides state-wise comparisons, treatment performance
analysis, historical trends and future waste generation
estimates.

The project is a software-based data analytics and machine
learning solution. It does not involve hardware devices,
IoT sensors or smart-bin implementation.
""")

st.markdown("---")

# EXPECTED OUTCOMES

st.header("📈 Expected Outcomes")

outcomes = [
    "Identification of states generating higher amounts of biomedical waste.",
    "Understanding of differences between waste generation and treatment.",
    "Comparison of treatment performance across states.",
    "Visualisation of historical biomedical waste trends.",
    "Estimated future biomedical waste generation for 2024–2027.",
    "Data-based recommendations to support better waste management planning."
]

for outcome in outcomes:
    st.markdown(f"- {outcome}")

st.markdown("---")

# MODEL LIMITATIONS

st.header("⚠️ Project Limitations")

st.write("""
- Predictions depend on the availability and quality of historical data.
- Missing or incomplete records may affect analysis.
- The model uses a limited historical period for training.
- Future predictions are estimates and should not be treated as exact values.
- Actual future waste generation may differ from model predictions.
""")

st.markdown("---")

# FOOTER

st.caption(
    "Biomedical Waste Intelligence | Academic Data Analytics "
    "and Machine Learning Project"
)