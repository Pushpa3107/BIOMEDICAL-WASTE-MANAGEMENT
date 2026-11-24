import pandas as pd
import numpy as np

from sklearn.linear_model import PoissonRegressor
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

from data_loader import load_data


FEATURES = [
    "Year",
    "State_UT_or_Reporting_Entity"
]

TARGET = "BMW_Generated_kg_per_day_as_reported"


# STEP 1: PREPARE DATA

def prepare_data():

    df = load_data()

    if df is None:
        return None

    df = df[FEATURES + [TARGET]].copy()

    df["Year"] = pd.to_numeric(
        df["Year"],
        errors="coerce"
    )

    df[TARGET] = pd.to_numeric(
        df[TARGET],
        errors="coerce"
    )

    df = df.dropna()

    df = df[df[TARGET] >= 0]

    return df


# STEP 2: CREATE ORIGINAL POISSON GLM MODEL

def create_model():

    preprocessor = ColumnTransformer(
        transformers=[
            (
                "state",
                OneHotEncoder(handle_unknown="ignore"),
                ["State_UT_or_Reporting_Entity"]
            ),
            (
                "year",
                "passthrough",
                ["Year"]
            )
        ]
    )

    model = Pipeline([
        ("preprocessor", preprocessor),
        (
            "regressor",
            PoissonRegressor(
                alpha=1.0,
                max_iter=1000
            )
        )
    ])

    return model


# STEP 3: TRAIN AND EVALUATE MODEL

def train_model():

    df = prepare_data()

    if df is None:
        return None, None

    # Training data: 2018–2022
    train_df = df[df["Year"] <= 2022].copy()

    # Testing data: 2023
    test_df = df[df["Year"] == 2023].copy()

    if train_df.empty or test_df.empty:
        raise ValueError(
            "Training or testing data is empty."
        )

    evaluation_model = create_model()

    evaluation_model.fit(
        train_df[FEATURES],
        train_df[TARGET]
    )

    predictions = evaluation_model.predict(
        test_df[FEATURES]
    )

    # State-wise evaluation

    test_results = test_df[
        ["Year", "State_UT_or_Reporting_Entity", TARGET]
    ].copy()

    test_results["Predicted_Waste"] = predictions

    test_results["Absolute_Error"] = abs(
        test_results[TARGET] -
        test_results["Predicted_Waste"]
    )

    print("\nSTATE-WISE MODEL EVALUATION (2023)")
    print("-----------------------------------")

    print(
        test_results[
            [
                "State_UT_or_Reporting_Entity",
                TARGET,
                "Predicted_Waste",
                "Absolute_Error"
            ]
        ].to_string(index=False)
    )

    # Overall evaluation metrics

    metrics = {
        "MAE": mean_absolute_error(
            test_df[TARGET],
            predictions
        ),

        "RMSE": np.sqrt(
            mean_squared_error(
                test_df[TARGET],
                predictions
            )
        ),

        "R2": r2_score(
            test_df[TARGET],
            predictions
        )
    }

    # STEP 4: TRAIN FINAL MODEL USING ALL AVAILABLE DATA

    final_model = create_model()

    final_model.fit(
        df[FEATURES],
        df[TARGET]
    )

    # STEP 5: DISPLAY MODEL COEFFICIENTS

    print("\nMODEL COEFFICIENTS")
    print("-------------------------")

    feature_names = (
        final_model
        .named_steps["preprocessor"]
        .get_feature_names_out()
    )

    coefficients = (
        final_model
        .named_steps["regressor"]
        .coef_
    )

    for name, coefficient in zip(
        feature_names,
        coefficients
    ):
        print(
            f"{name}: {coefficient:.8f}"
        )

    return final_model, {
        "metrics": metrics,
        "training_records": len(train_df),
        "testing_records": len(test_df),
        "final_training_records": len(df),
        "historical_data": df
    }


# STEP 6: PREDICT FUTURE BIOMEDICAL WASTE

def predict_future(final_model, state):

    years = [
        2024,
        2025,
        2026,
        2027
    ]

    future_data = pd.DataFrame({
        "Year": years,

        "State_UT_or_Reporting_Entity": [
            state
        ] * len(years)
    })

    predictions = final_model.predict(
        future_data
    )

    results = pd.DataFrame({
        "Year": years,

        "Predicted_BMW_Generated_kg_per_day":
            predictions
    })

    return results


# STEP 7: RUN MODEL

if __name__ == "__main__":

    model, results = train_model()

    if model is not None:

        print("\nPOISSON GLM MODEL")
        print("-------------------------")

        print(
            "Model trained successfully!"
        )

        print(
            "Evaluation training records:",
            results["training_records"]
        )

        print(
            "Testing records:",
            results["testing_records"]
        )

        print(
            "Final model training records:",
            results["final_training_records"]
        )

        print("\n2023 Test Performance:")

        print(
            "MAE:",
            results["metrics"]["MAE"]
        )

        print(
            "RMSE:",
            results["metrics"]["RMSE"]
        )

        print(
            "R2 Score:",
            results["metrics"]["R2"]
        )

        print(
            "\nFinal model is ready for future predictions."
        )