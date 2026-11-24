import streamlit as st
import pandas as pd
import plotly.express as px

from data_loader import load_data


st.set_page_config(
    page_title="BMW Smart Insights",
    page_icon="💡",
    layout="wide"
)


# LOAD DATA

df = load_data()

st.title("💡 Biomedical Waste Smart Insights")

st.write(
    "Discover important patterns and insights from "
    "biomedical waste data across India."
)

if df is None:
    st.error("Unable to load the biomedical waste dataset.")
    st.stop()


# DATA PREPARATION

required_columns = [
    "Year",
    "State_UT_or_Reporting_Entity",
    "BMW_Generated_kg_per_day_as_reported",
    "BMW_Treated_kg_per_day_as_reported",
    "BMW_Treatment_Gap_kg_per_day_calculated",
    "BMW_Treatment_Ratio_percent_calculated"
]

missing_columns = [
    col for col in required_columns if col not in df.columns
]

if missing_columns:
    st.error(f"Missing dataset columns: {missing_columns}")
    st.stop()

df = df[required_columns].copy()

numeric_columns = [
    "Year",
    "BMW_Generated_kg_per_day_as_reported",
    "BMW_Treated_kg_per_day_as_reported",
    "BMW_Treatment_Gap_kg_per_day_calculated",
    "BMW_Treatment_Ratio_percent_calculated"
]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df["State_UT_or_Reporting_Entity"] = (
    df["State_UT_or_Reporting_Entity"].astype(str).str.strip()
)

df = df.dropna(
    subset=["Year", "BMW_Generated_kg_per_day_as_reported"]
)

df = df[
    df["State_UT_or_Reporting_Entity"].ne("")
    & df["State_UT_or_Reporting_Entity"].ne("nan")
]

if df.empty:
    st.error("No valid records are available for analysis.")
    st.stop()

latest_year = int(df["Year"].max())

latest_data = df[df["Year"] == latest_year].copy()


# KEY STATISTICS

st.subheader("📊 Key Biomedical Waste Statistics")

total_generated = latest_data[
    "BMW_Generated_kg_per_day_as_reported"
].sum()

total_treated = latest_data[
    "BMW_Treated_kg_per_day_as_reported"
].sum()

total_gap = latest_data[
    "BMW_Treatment_Gap_kg_per_day_calculated"
].sum()

if pd.notna(total_generated) and total_generated != 0:
    overall_ratio = (total_treated / total_generated) * 100
else:
    overall_ratio = None

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Waste Generated",
    f"{total_generated:,.2f} kg/day"
)

col2.metric(
    "Total Waste Treated",
    f"{total_treated:,.2f} kg/day"
)

col3.metric(
    "Treatment Gap",
    f"{total_gap:,.2f} kg/day"
)

col4.metric(
    "Treatment Ratio",
    f"{overall_ratio:.2f}%" if overall_ratio is not None else "N/A"
)

st.caption(
    f"Statistics are calculated from available records for {latest_year}."
)


# STATE-WISE AGGREGATION

state_data = latest_data.groupby(
    "State_UT_or_Reporting_Entity",
    as_index=False
).agg({
    "BMW_Generated_kg_per_day_as_reported": "sum",
    "BMW_Treated_kg_per_day_as_reported": "sum",
    "BMW_Treatment_Gap_kg_per_day_calculated": "sum"
})

state_data["Treatment_Ratio"] = (
    state_data["BMW_Treated_kg_per_day_as_reported"]
    / state_data["BMW_Generated_kg_per_day_as_reported"].replace(0, pd.NA)
) * 100


# TOP WASTE GENERATING STATES

st.markdown("---")
st.subheader("🏥 Top 5 Biomedical Waste Generating States")

top_states = state_data.nlargest(
    5,
    "BMW_Generated_kg_per_day_as_reported"
)

fig_top = px.bar(
    top_states.sort_values(
        "BMW_Generated_kg_per_day_as_reported"
    ),
    x="BMW_Generated_kg_per_day_as_reported",
    y="State_UT_or_Reporting_Entity",
    orientation="h",
    title=f"Top 5 Waste Generating States – {latest_year}",
    labels={
        "BMW_Generated_kg_per_day_as_reported": "Waste Generated (kg/day)",
        "State_UT_or_Reporting_Entity": "State / UT"
    }
)

st.plotly_chart(fig_top, use_container_width=True)


# TREATMENT GAP ANALYSIS

st.markdown("---")
st.subheader("⚠️ Treatment Gap Analysis")

gap_data = state_data.dropna(
    subset=["BMW_Treatment_Gap_kg_per_day_calculated"]
).nlargest(
    5,
    "BMW_Treatment_Gap_kg_per_day_calculated"
)

fig_gap = px.bar(
    gap_data.sort_values(
        "BMW_Treatment_Gap_kg_per_day_calculated"
    ),
    x="BMW_Treatment_Gap_kg_per_day_calculated",
    y="State_UT_or_Reporting_Entity",
    orientation="h",
    title=f"States with Highest Treatment Gap – {latest_year}",
    labels={
        "BMW_Treatment_Gap_kg_per_day_calculated": "Treatment Gap (kg/day)",
        "State_UT_or_Reporting_Entity": "State / UT"
    }
)

st.plotly_chart(fig_gap, use_container_width=True)


# TREATMENT PERFORMANCE

st.markdown("---")
st.subheader("📈 Treatment Performance Across States")

performance_data = state_data.dropna(
    subset=["Treatment_Ratio"]
).sort_values(
    "Treatment_Ratio",
    ascending=False
)

fig_performance = px.bar(
    performance_data,
    x="State_UT_or_Reporting_Entity",
    y="Treatment_Ratio",
    title=f"State-wise Biomedical Waste Treatment Ratio – {latest_year}",
    labels={
        "State_UT_or_Reporting_Entity": "State / UT",
        "Treatment_Ratio": "Treatment Ratio (%)"
    }
)

fig_performance.update_layout(xaxis_tickangle=-45)

st.plotly_chart(fig_performance, use_container_width=True)


# YEAR-WISE TRENDS

st.markdown("---")
st.subheader("📅 Year-wise Biomedical Waste Trends")

year_data = df.groupby(
    "Year",
    as_index=False
).agg({
    "BMW_Generated_kg_per_day_as_reported": "sum",
    "BMW_Treated_kg_per_day_as_reported": "sum"
})

fig_trend = px.line(
    year_data,
    x="Year",
    y=[
        "BMW_Generated_kg_per_day_as_reported",
        "BMW_Treated_kg_per_day_as_reported"
    ],
    markers=True,
    title="Biomedical Waste Generation vs Treatment Over Time",
    labels={
        "Year": "Year",
        "value": "Waste (kg/day)",
        "variable": "Category"
    }
)

st.plotly_chart(fig_trend, use_container_width=True)


# AUTOMATED RECOMMENDATIONS

st.markdown("---")
st.subheader("🤖 Automated Data-Based Recommendations")

if not top_states.empty:
    highest_state = top_states.iloc[0]

    st.info(
        f"**High waste generation:** "
        f"{highest_state['State_UT_or_Reporting_Entity']} "
        f"has the highest reported biomedical waste generation "
        f"among the available records for {latest_year}."
    )

if not gap_data.empty:
    highest_gap_state = gap_data.iloc[0]

    if highest_gap_state["BMW_Treatment_Gap_kg_per_day_calculated"] > 0:
        st.warning(
            f"**Treatment gap:** "
            f"{highest_gap_state['State_UT_or_Reporting_Entity']} "
            f"has the highest positive treatment gap. "
            f"Authorities should investigate treatment capacity "
            f"and waste management requirements."
        )
    else:
        st.success(
            "No positive treatment gap was found in the displayed top states."
        )

if not performance_data.empty:
    lowest_performance = performance_data.iloc[-1]

    st.info(
        f"**Treatment performance:** "
        f"{lowest_performance['State_UT_or_Reporting_Entity']} "
        f"has the lowest calculated treatment ratio among states "
        f"with available values for {latest_year}. "
        f"Further monitoring may be useful."
    )

st.caption(
    "Insights and recommendations are generated from the available "
    "dataset values. Missing records are not treated as zero."
)