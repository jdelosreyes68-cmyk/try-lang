import streamlit as st
import plotly.express as px
from utils.config import PALETTE
from utils.results import CLUSTERS
from utils.ui import apply_theme, hero, kpi, polish
from utils.analysis import run_kmeans

st.set_page_config(page_title="Behavioral Clustering", page_icon="🌿", layout="wide")
apply_theme()
hero("Behavioral Clustering", "K-Means segmentation of community conservation behavior")
a,b,c = st.columns(3)
with a: kpi("Selected cluster count", "3", "Reported optimal k")
with b: kpi("Silhouette score", "0.1149", "Reported result")
with c: kpi("Largest segment", "54.72%", "Passive Bystanders")
fig = px.bar(CLUSTERS, x="Behavioral segment", y="Respondents",
             color="Behavioral segment", color_discrete_sequence=PALETTE,
             text="Respondents", title="Respondents per behavioral segment")
fig.update_traces(textposition="outside")
st.plotly_chart(polish(fig), use_container_width=True)
fig = px.bar(CLUSTERS, x="Behavioral segment", y="Composite score",
             color="Behavioral segment", color_discrete_sequence=PALETTE,
             text="Composite score", title="Reported composite scores")
fig.update_traces(texttemplate="%{text:.2f}", textposition="outside")
fig.update_yaxes(range=[0,5], title="Composite score")
st.plotly_chart(polish(fig), use_container_width=True)
st.subheader("Cluster-based program direction")
st.markdown("""
- **Active Conservationists:** peer support, community coordination, and conservation leadership.
- **Emerging Participants:** practical training, guided activities, and small responsibilities.
- **Passive Bystanders:** accessible entry-level activities, clear information, and community clean-ups.
""")
st.warning("The manuscript also mentions a four-group breakdown in another section. This page uses the primary three-cluster solution and does not combine the two versions.")

if st.session_state.get("survey_df") is not None:
    st.divider()
    st.subheader("Optional: run K-Means on the uploaded dataset")
    df = st.session_state.survey_df
    cols = st.multiselect("Select survey variables (exclude identifiers and free-text fields)", df.columns.tolist())
    k = st.slider("Number of clusters", 2, min(8, max(2, len(df)-1)), 3)
    if st.button("Run exploratory K-Means"):
        try:
            labels, score = run_kmeans(df, cols, k)
            result = df.copy()
            result["Exploratory cluster"] = labels
            st.success(f"Exploratory silhouette score: {score:.4f}" if score is not None else "Clustering completed.")
            st.dataframe(result.head(50), use_container_width=True)
            st.download_button("Download cluster assignments", result.to_csv(index=False).encode(), "exploratory_clusters.csv", "text/csv")
            st.caption("This is a fresh exploratory run on the uploaded data. It is not automatically the same as the manuscript's reported clustering.")
        except Exception as e:
            st.error(str(e))
