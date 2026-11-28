import streamlit as st
import plotly.express as px
from utils.config import PAGE_TITLE, GREEN, TEAL, SAGE, PALETTE
from utils.results import CONSTRUCTS, CLUSTERS, MODELS
from utils.ui import apply_theme, hero, kpi, polish

st.set_page_config(page_title=PAGE_TITLE, page_icon="🌿", layout="wide")
apply_theme()

hero("Agusan Marsh Conservation Analytics",
     "Understanding community conservation behavior through survey-based data mining")
st.markdown(
    '<div class="note"><b>Data transparency:</b> Figures on this dashboard are aggregate '
    'results reported in the manuscript. No missing respondent records, individual cluster '
    'labels, or new model results have been invented.</div>', unsafe_allow_html=True
)

c = st.columns(4)
with c[0]: kpi("Survey respondents", "159", "Manuscript study sample")
with c[1]: kpi("Primary K-Means groups", "3", "Reported optimal solution")
with c[2]: kpi("High participation likelihood", "61%", "Reported prediction target")
with c[3]: kpi("Significant demographic factors", "2", "Occupation and distance")

left, right = st.columns([1.15, 1])
with left:
    fig = px.bar(CONSTRUCTS, x="Construct", y="Mean score", color="Construct",
                 text="Mean score", color_discrete_sequence=PALETTE,
                 title="Mean scores by conservation construct")
    fig.update_traces(texttemplate="%{text:.2f}", textposition="outside")
    fig.update_yaxes(range=[0, 5], title="Mean score")
    st.plotly_chart(polish(fig), use_container_width=True)
with right:
    fig = px.pie(CLUSTERS, names="Behavioral segment", values="Respondents",
                 hole=.56, color_discrete_sequence=PALETTE,
                 title="Reported three-cluster distribution")
    fig.update_traces(textposition="inside", textinfo="percent+label")
    st.plotly_chart(polish(fig), use_container_width=True)

st.subheader("Key findings")
a, b = st.columns(2)
with a:
    st.markdown("- **Passive Bystanders** are the largest reported group (54.72%).")
    st.markdown("- Awareness has the strongest reported correlation with participation (r = 0.404).")
    st.markdown("- Occupation and distance were significant in the reported tests.")
with b:
    st.markdown("- Decision Tree achieved the highest reported accuracy (62.50%).")
    st.markdown("- Open-ended responses raised waste, pollution, and illegal fishing concerns.")
    st.markdown("- Use the sidebar pages to explore each study objective.")
st.sidebar.info("Study area: Agusan Marsh Wildlife Sanctuary, San Marcos, Bunawan, Agusan del Sur.")
st.sidebar.caption("Research scope: survey-based community conservation behavior.")
