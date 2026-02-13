import pandas as pd
import streamlit as st

@st.cache_data
def load_financial_data(path: str) -> pd.DataFrame:
    df = pd.read_excel(path)
    df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]
    df["company"] = df["company"].astype(str).str.strip().str.lower()
    df["fiscal_year"] = pd.to_numeric(df["fiscal_year"], errors="coerce").astype(int)
    return df
