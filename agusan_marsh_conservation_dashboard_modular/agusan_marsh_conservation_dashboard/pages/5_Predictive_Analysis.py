import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
from utils.config import GREEN, TEAL, SAGE
from utils.results import MODELS, DECISION_TREE_METRICS
from utils.ui import apply_theme, hero, polish
from utils.analysis import compare_classifiers

st.set_page_config(page_title="Predictive Analysis", page_icon="🌿", layout="wide")
apply_theme()
hero("Predictive Analysis", "Comparison of the supervised classifiers reported in the manuscript")
fig = go.Figure()
fig.add_trace(go.Bar(name="Accuracy", x=MODELS["Model"], y=MODELS["Accuracy"], marker_color=GREEN))
fig.add_trace(go.Bar(name="AUC", x=MODELS["Model"], y=MODELS["AUC"], marker_color=TEAL))
fig.update_layout(barmode="group", title="Reported model performance comparison",
                  yaxis=dict(title="Score", range=[0,1]))
st.plotly_chart(polish(fig, 390), use_container_width=True)
st.dataframe(MODELS.style.format({"Accuracy":"{:.2%}", "AUC":"{:.4f}"}),
             use_container_width=True, hide_index=True)
st.markdown("**Best reported model:** Decision Tree (accuracy 62.50%, AUC 0.6599).")
st.write("Decision Tree precision, recall, and F1-score were each reported as 0.6842.")
st.info("The manuscript reports 61% high-likelihood and 39% low/neutral future participation. This is a study-level result, not a live prediction for an individual resident.")
fig = px.pie(names=["High likelihood", "Low / Neutral"], values=[61,39],
             hole=.58, color_discrete_sequence=[GREEN,SAGE],
             title="Reported future participation likelihood")
st.plotly_chart(polish(fig, 320), use_container_width=True)

if st.session_state.get("survey_df") is not None:
    st.divider()
    st.subheader("Optional: exploratory model comparison on uploaded data")
    df = st.session_state.survey_df
    target = st.selectbox("Choose the participation outcome / target column", df.columns.tolist())
    predictors = st.multiselect("Choose predictor columns", [c for c in df.columns if c != target])
    st.caption("Do not include variables derived directly from the target. Check for target leakage before running.")
    if st.button("Run exploratory classifiers"):
        try:
            result = compare_classifiers(df, predictors, target)
            st.dataframe(result.style.format({c:"{:.3f}" for c in result.select_dtypes("number").columns}),
                         use_container_width=True, hide_index=True)
            st.download_button("Download exploratory metrics", result.to_csv(index=False).encode(),
                               "exploratory_model_metrics.csv", "text/csv")
            st.caption("Metrics are recalculated from the uploaded file and may differ from manuscript results.")
        except Exception as e:
            st.error(str(e))
