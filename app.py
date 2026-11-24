import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Biomedical Waste Intelligence",
    page_icon="♻️",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
.stApp {
    background-color: #f4f8fb;
}

.hero {
    background: linear-gradient(120deg, #073b4c, #087e8b);
    padding: 55px 35px;
    border-radius: 18px;
    color: white;
    text-align: center;
}

.hero h1 {
    font-size: 38px;
    color: white;
}

.hero p {
    font-size: 18px;
    color: #e5f5f5;
}

.feature {
    background: white;
    padding: 24px;
    border-radius: 14px;
    border: 1px solid #dce8ed;
    min-height: 190px;
}

.feature h3 {
    color: #087e8b;
}
</style>
""", unsafe_allow_html=True)

# Sidebar
st.sidebar.title("♻️ BMW Intelligence")
st.sidebar.write("Biomedical Waste Management System")
st.sidebar.markdown("---")
st.sidebar.info("India | Data Analytics & Machine Learning")

# Homepage
st.markdown("""
<div class="hero">
    <h1>BIOMEDICAL WASTE INTELLIGENCE</h1>
    <p>Data-Driven Analysis and Waste Generation Prediction</p>
    <p>Transforming biomedical waste data into meaningful insights.</p>
</div>
""", unsafe_allow_html=True)

st.write("")

st.markdown("## Welcome to Our Project")

st.write("""
Biomedical waste management is an important part of healthcare
and environmental protection.

Our project uses data analytics and machine learning to study
biomedical waste generation, treatment performance and future
waste generation trends across India.
""")

st.markdown("## What Can You Explore?")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="feature">
        <h3>📊 Data Analytics</h3>
        <p>Explore state-wise biomedical waste generation,
        treatment and management performance.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature">
        <h3>🤖 Waste Prediction</h3>
        <p>Use machine learning to estimate future
        biomedical waste generation.</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="feature">
        <h3>💡 Smart Insights</h3>
        <p>Understand treatment gaps and identify
        areas that need better waste management.</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

st.markdown("### Our Objective")

st.write("""
To support better biomedical waste management decisions through
data analysis, visualisation and predictive modelling.
""")

st.caption("Biomedical Waste Intelligence | Academic Project")