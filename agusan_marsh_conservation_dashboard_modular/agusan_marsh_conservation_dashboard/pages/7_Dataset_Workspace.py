import streamlit as st
from utils.data_processing import load_uploaded_file, quality_report
from utils.ui import apply_theme, hero

st.set_page_config(page_title="Dataset Workspace", page_icon="🌿", layout="wide")
apply_theme()
hero("Dataset Workspace", "Upload, inspect, and prepare the original survey export")
st.markdown('<div class="note">The dashboard can display manuscript aggregate results without a file. Upload the complete survey export to enable respondent-level inspection and exploratory analysis.</div>', unsafe_allow_html=True)
uploaded = st.file_uploader("Upload survey data (CSV or Excel)", type=["csv","xlsx","xls"])
if uploaded is not None:
    try:
        df = load_uploaded_file(uploaded)
        st.session_state.survey_df = df
        st.success(f"Loaded {len(df):,} rows and {len(df.columns)} columns.")
    except Exception as exc:
        st.error(f"Could not read file: {exc}")

df = st.session_state.get("survey_df")
if df is not None:
    st.subheader("Dataset preview")
    report = quality_report(df)
    a,b,c,d = st.columns(4)
    a.metric("Rows", f"{report['rows']:,}")
    b.metric("Columns", f"{report['columns']:,}")
    c.metric("Duplicate rows", f"{report['duplicate_rows']:,}")
    d.metric("Missing cells", f"{report['missing_cells']:,}")
    st.dataframe(df.head(50), use_container_width=True)
    missing = df.isna().sum().rename("Missing values").reset_index().rename(columns={"index":"Column"})
    left,right = st.columns(2)
    with left:
        st.subheader("Missing values by column")
        st.dataframe(missing.sort_values("Missing values", ascending=False),
                     use_container_width=True, hide_index=True)
    with right:
        st.subheader("Column data types")
        types = df.dtypes.astype(str).rename("Data type").reset_index().rename(columns={"index":"Column"})
        st.dataframe(types, use_container_width=True, hide_index=True)
    st.download_button("Download loaded data as CSV", df.to_csv(index=False).encode("utf-8"),
                       "agusan_marsh_survey_loaded.csv", "text/csv")
else:
    st.info("No respondent-level dataset uploaded yet. The manuscript-based summary pages remain available.")
st.subheader("Data integrity note")
st.write("Use the complete survey export with its original column headers. The partial tab-separated excerpt previously shared does not establish the complete 159-row dataset or its field mapping.")
