# Biomedical Waste Intelligence
## Project Architecture

```mermaid
flowchart TD

    A["Biomedical Waste Dataset<br/>Excel File"]

    B["Data Preprocessing<br/>Python, Pandas, NumPy"]

    C["Exploratory Data Analysis<br/>Generation, Treatment and Treatment Gap"]

    D["Power BI Dashboard<br/>Interactive Visualizations"]

    E["Poisson GLM Machine Learning Model<br/>Scikit-learn"]

    F["Model Evaluation<br/>MAE, RMSE and R²"]

    G["Future Waste Prediction<br/>2024–2027"]

    H["Streamlit Web Application"]

    I["Waste Prediction Page"]

    J["Smart Insights<br/>Automated Recommendations"]

    K["Power BI Dashboard Page"]

    L["About Project Page"]

    A --> B
    B --> C
    C --> D
    C --> E
    E --> F
    F --> G

    D --> H
    G --> H
    C --> H

    H --> I
    H --> J
    H --> K
    H --> L
```