🏥 Biomedical Waste Intelligence

Data-Driven Analysis and Waste Generation Prediction

An end-to-end data analytics and machine learning project focused on analysing biomedical waste generation, treatment efficiency and future waste generation trends across Indian States and Union Territories.

📌 Project Overview

Biomedical waste management is an important environmental and public health concern. This project uses data analytics, interactive visualisations and machine learning to understand biomedical waste generation and treatment patterns in India.

The project aims to identify high-waste-generating regions, analyse treatment gaps, evaluate treatment efficiency and estimate future biomedical waste generation.

🎯 Objectives

- Analyse state-wise biomedical waste generation across India.
- Compare biomedical waste generated and treated.
- Identify states with higher treatment gaps.
- Evaluate biomedical waste treatment efficiency.
- Visualise historical trends using Power BI.
- Predict future biomedical waste generation using a Poisson Generalized Linear Model (GLM).
- Present analytical results through an interactive Streamlit website.

✨ Key Features

1. Power BI Dashboard

- Key performance indicators for waste generation and treatment.
- State-wise waste generation analysis.
- Generated versus treated waste comparison.
- Treatment gap and treatment ratio analysis.
- Geographical visualisation of biomedical waste data.
- Historical yearly trends.

2. Machine Learning Prediction

- Poisson GLM-based prediction model.
- State-wise biomedical waste generation estimates.
- Future predictions for 2024, 2025, 2026 and 2027.
- Model evaluation using MAE, RMSE and R².

3. Smart Insights

- Identification of top waste-generating states.
- Treatment gap analysis.
- Treatment performance comparison.
- Automated analytical insights and recommendations.

4. Project Website

- Built using Streamlit.
- Interactive visualisations using Plotly.
- Integrated Power BI dashboard report.
- Dedicated pages for dashboard, predictions, insights and project information.

🛠️ Technologies Used

Technology| Purpose
Python| Programming
Pandas| Data preprocessing
NumPy| Numerical operations
Scikit-learn| Machine learning
Poisson GLM| Waste generation prediction
Plotly| Interactive visualisation
Power BI| Business intelligence dashboard
Streamlit| Website development
Excel| Dataset storage

📊 Dataset Information

- Data coverage: 2018–2023
- Reporting entities: 36 States and Union Territories
- Original state-wise records: 216
- Usable records after numeric conversion and missing-value removal: 210
- Target variable: Biomedical Waste Generated (kg/day)

The dataset contains information about biomedical waste generation, treatment, treatment gaps, treatment ratios and hospital-related indicators.

🤖 Machine Learning Model

Algorithm: Poisson Generalized Linear Model (Poisson GLM)

Model configuration:

- Training period: 2018–2022
- Testing period: 2023
- Final model training period: 2018–2023
- Prediction period: 2024–2027

Model Evaluation Results

Metric| Result
MAE| 4,066.48
RMSE| 8,706.88
R² Score| 0.8829

These results represent the model's evaluation on the 2023 test data. Future predictions are estimates based on historical patterns and should not be interpreted as guaranteed outcomes.

🏗️ Project Architecture

The project follows this workflow:

1. Data Collection
2. Data Preprocessing
3. Exploratory Data Analysis
4. Power BI Dashboard Development
5. Poisson GLM Model Development
6. Model Evaluation
7. Future Waste Generation Prediction
8. Streamlit Website Development

Refer to "project_architecture.md" for the architecture diagram.

📁 Project Structure

BIOMEDICAL-WASTE-MANAGEMENT/
│
├── app.py
├── data_loader.py
├── ml_model.py
├── ml_model_backup.py
├── project_architecture.md
├── README.md
├── biomedical final dataset.xlsx
│
├── assets/
│   └── biomedical_dashboard.pdf
│
└── pages/
    ├── _Dashboard.py
    ├── _Waste_Prediction.py
    ├── _Smart_Insights.py
    └── _About_Project.py

🚀 How to Run the Project

Step 1: Clone the repository

git clone https://github.com/YOUR-USERNAME/BIOMEDICAL-WASTE-MANAGEMENT.git

Replace "YOUR-USERNAME" with your GitHub username.

Step 2: Open the project folder

cd BIOMEDICAL-WASTE-MANAGEMENT

Step 3: Create a virtual environment

python -m venv .venv

Step 4: Activate the environment

For Windows PowerShell:

.venv\Scripts\Activate.ps1

Step 5: Install required libraries

pip install streamlit pandas numpy scikit-learn plotly openpyxl

Step 6: Run the Streamlit application

streamlit run app.py

The website will open in your browser.

⚠️ Project Limitations

- Historical data is limited to the 2018–2023 period.
- Missing or unreported values may affect analysis.
- Future predictions are estimates based on the available historical data.
- The model does not guarantee actual future waste generation.
- The dashboard report is integrated as a PDF rather than a live Power BI report.

🌱 Project Scope

This project focuses on data analytics, visualisation and machine learning for biomedical waste management.

It does not involve hardware development, IoT devices or physical smart bins.

🔮 Future Enhancements

- Improve prediction performance using additional historical data.
- Compare multiple regression and statistical models.
- Add prediction uncertainty analysis.
- Expand analytical insights and visual reporting.
- Integrate updated official datasets.

👩‍💻 Project Category

Research | Environmental Analytics | Data Science | Machine Learning

---

Developed as an engineering academic project focused on data-driven biomedical waste management in India.