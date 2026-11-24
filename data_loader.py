import pandas as pd
import streamlit as st

# Excel dataset filename
FILE_PATH = "biomedical final dataset.xlsx"

@st.cache_data
def load_data():
    try:
        # Load the state-wise data
        df = pd.read_excel(
            FILE_PATH,
            sheet_name="State-wise 6 Years"
        )
        return df

    except Exception as e:
        st.error(f"Error loading dataset: {e}")
        return None
if __name__ == "__main__":
    df = load_data()

    if df is not None:
        print("Dataset loaded successfully!")
        print("Shape:", df.shape)
        print("\nFirst 5 rows:")
        print(df.head())
        print("\nColumn names:")
        print(df.columns.tolist())