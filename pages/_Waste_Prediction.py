import streamlit as st
import pandas as pd
import plotly.express as px

from ml_model import train_model, predict_future

st.set_page_config(
    page_title="BMW Waste Prediction",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Biomedical Waste Generation Prediction")

st.write(
    "Predict future biomedical waste generation "
    "using the Poisson GLM Machine Learning model."
)

st.markdown("---")

# Train the machine learning model
with st.spinner("Training Poisson GLM model..."):
    model, results = train_model()

if model is None:
    st.error("Unable to train the prediction model.")
    st.stop()

st.success("Poisson GLM model is ready!")

# Model performance
st.subheader("Model Performance (2023 Test Data)")

col1, col2, col3 = st.columns(3)

col1.metric(
    "MAE",
    f"{results['metrics']['MAE']:,.2f} kg/day"
)

col2.metric(
    "RMSE",
    f"{results['metrics']['RMSE']:,.2f} kg/day"
)

col3.metric(
    "R² Score",
    f"{results['metrics']['R2']:.3f}"
)

st.markdown("---")

# State selection
st.subheader("🔮 Predict Future Biomedical Waste")

historical_df = results["historical_data"]

states = sorted(
    historical_df["State_UT_or_Reporting_Entity"]
    .dropna()
    .unique()
    .tolist()
)

selected_state = st.selectbox(
    "Select State / Union Territory",
    states
)

if st.button("Predict Biomedical Waste", type="primary"):

    # Historical data for selected state
    state_history = historical_df[
        historical_df["State_UT_or_Reporting_Entity"]
        == selected_state
    ].sort_values("Year").copy()

    # Future predictions
    future_results = predict_future(
        model,
        selected_state
    )

    st.markdown("---")

    # Future prediction table
    st.subheader(
        f"Predicted Waste Generation – {selected_state}"
    )

    st.dataframe(
        future_results.style.format({
            "Predicted_BMW_Generated_kg_per_day": "{:,.2f}"
        }),
        use_container_width=True
    )

    # Future prediction graph
    future_fig = px.line(
        future_results,
        x="Year",
        y="Predicted_BMW_Generated_kg_per_day",
        markers=True,
        title=f"Future BMW Waste Prediction – {selected_state}",
        labels={
            "Year": "Year",
            "Predicted_BMW_Generated_kg_per_day":
                "Predicted Waste (kg/day)"
        }
    )

    future_fig.update_xaxes(
        tickmode="linear",
        tick0=2024,
        dtick=1
    )

    st.plotly_chart(
        future_fig,
        use_container_width=True
    )

    # Prepare actual historical data
    actual_data = state_history[
        ["Year", "BMW_Generated_kg_per_day_as_reported"]
    ].rename(columns={
        "BMW_Generated_kg_per_day_as_reported":
            "Waste Generation"
    }).copy()

    actual_data["Data Type"] = "Actual"

    # Prepare predicted data
    predicted_data = future_results[
        ["Year", "Predicted_BMW_Generated_kg_per_day"]
    ].rename(columns={
        "Predicted_BMW_Generated_kg_per_day":
            "Waste Generation"
    }).copy()

    predicted_data["Data Type"] = "Predicted"

    # Combine actual and predicted records
    comparison_df = pd.concat(
        [actual_data, predicted_data],
        ignore_index=True
    )

    comparison_df["Year"] = pd.to_numeric(
        comparison_df["Year"],
        errors="coerce"
    )

    comparison_df["Waste Generation"] = pd.to_numeric(
        comparison_df["Waste Generation"],
        errors="coerce"
    )

    comparison_df = comparison_df.dropna(
        subset=["Year", "Waste Generation"]
    ).sort_values("Year")

    # Actual vs predicted comparison graph
    st.markdown("---")

    st.subheader("Historical vs Future Prediction Comparison")

    comparison_fig = px.line(
        comparison_df,
        x="Year",
        y="Waste Generation",
        color="Data Type",
        markers=True,
        title=f"Actual vs Predicted BMW Generation – {selected_state}",
        labels={
            "Year": "Year",
            "Waste Generation": "Biomedical Waste (kg/day)",
            "Data Type": "Data Type"
        },
        category_orders={
            "Data Type": ["Actual", "Predicted"]
        }
    )

    comparison_fig.update_xaxes(
        type="linear",
        tickmode="array",
        tickvals=list(range(2018, 2028)),
        ticktext=[str(year) for year in range(2018, 2028)],
        range=[2017.5, 2027.5],
        title="Year"
    )

    comparison_fig.update_layout(
        hovermode="x unified",
        legend_title_text="Data Type"
    )

    st.plotly_chart(
        comparison_fig,
        use_container_width=True
    )

    st.info(
        "2024–2027 values are model-based estimates, "
        "not official reported biomedical waste figures."
    )

    # Historical graph
    st.markdown("---")

    st.subheader(
        f"Historical Biomedical Waste Data – {selected_state}"
    )

    history_fig = px.line(
        state_history,
        x="Year",
        y="BMW_Generated_kg_per_day_as_reported",
        markers=True,
        title=f"Historical Waste Generation – {selected_state}",
        labels={
            "Year": "Year",
            "BMW_Generated_kg_per_day_as_reported":
                "Reported Waste (kg/day)"
        }
    )

    history_fig.update_xaxes(
        tickmode="linear",
        tick0=2018,
        dtick=1
    )

    st.plotly_chart(
        history_fig,
        use_container_width=True
    )
    # All-State Future Predictions
st.markdown("---")

st.subheader("🇮🇳 Future Biomedical Waste Predictions – All States")

all_state_results = []

for state in states:
    state_predictions = predict_future(model, state)

    state_predictions["State"] = state

    all_state_results.append(state_predictions)

all_states_df = pd.concat(
    all_state_results,
    ignore_index=True
)

st.write("Predicted biomedical waste generation for all states and UTs (2024–2027).")

st.dataframe(
    all_states_df[
        ["State", "Year", "Predicted_BMW_Generated_kg_per_day"]
    ].style.format({
        "Predicted_BMW_Generated_kg_per_day": "{:,.2f}"
    }),
    use_container_width=True
)
st.markdown("---")

st.subheader("All-State Waste Generation Comparison")

selected_year = st.selectbox(
    "Select prediction year for comparison",
    [2024, 2025, 2026, 2027],
    key="all_state_comparison_year"
)

comparison_data = all_states_df[
    all_states_df["Year"] == selected_year
].sort_values(
    "Predicted_BMW_Generated_kg_per_day",
    ascending=False
)

comparison_fig = px.bar(
    comparison_data,
    x="State",
    y="Predicted_BMW_Generated_kg_per_day",
    title=f"Predicted Biomedical Waste Generation Across States – {selected_year}",
    labels={
        "State": "State / Union Territory",
        "Predicted_BMW_Generated_kg_per_day": "Predicted Waste (kg/day)"
    }
)

comparison_fig.update_layout(
    xaxis_tickangle=-45
)

st.plotly_chart(
    comparison_fig,
    use_container_width=True
)
# MODEL INFORMATION

st.markdown("---")

st.header("🤖 Machine Learning Model Information")

st.write(
    "This project uses a Poisson Generalized Linear Model "
    "(Poisson GLM) to estimate biomedical waste generation "
    "across Indian states and Union Territories."
)

st.subheader("Model Training and Testing")

col1, col2, col3 = st.columns(3)

col1.metric("Algorithm", "Poisson GLM")
col2.metric("Training Period", "2018–2022")
col3.metric("Testing Period", "2023")

st.subheader("Model Performance")

metric1, metric2, metric3 = st.columns(3)

metric1.metric("MAE", "4,066.48 kg/day")
metric2.metric("RMSE", "8,706.88 kg/day")
metric3.metric("R² Score", "0.8829")

st.caption(
    "Performance metrics are based on evaluation using "
    "the 2023 holdout dataset."
)

st.subheader("Future Prediction Period")

st.write(
    "The final model is trained using all available valid "
    "historical records from 2018–2023 to generate estimates "
    "for 2024, 2025, 2026 and 2027."
)

with st.expander("⚠️ Model Limitations"):

    st.write("""
    - Predictions are estimates, not confirmed actual values.
    - The model uses a limited historical period.
    - Missing or incomplete historical records may affect results.
    - Future changes in healthcare activity and waste management
      may cause actual values to differ from predictions.
    """)