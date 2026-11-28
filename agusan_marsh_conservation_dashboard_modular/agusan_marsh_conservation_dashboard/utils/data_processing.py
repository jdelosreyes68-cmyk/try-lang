import pandas as pd

def normalize_headers(df):
    """Trim column labels while preserving the original wording otherwise."""
    out = df.copy()
    out.columns = [str(c).strip() for c in out.columns]
    return out

def load_uploaded_file(uploaded_file):
    name = uploaded_file.name.lower()
    if name.endswith(".csv"):
        return normalize_headers(pd.read_csv(uploaded_file))
    if name.endswith((".xlsx", ".xls")):
        return normalize_headers(pd.read_excel(uploaded_file))
    raise ValueError("Unsupported file type. Upload CSV or Excel.")

def quality_report(df):
    return {
        "rows": len(df),
        "columns": len(df.columns),
        "duplicate_rows": int(df.duplicated().sum()),
        "missing_cells": int(df.isna().sum().sum()),
        "columns_with_missing": int((df.isna().sum() > 0).sum())
    }
