import streamlit as st
import plotly.express as px
from utils.config import GREEN, SAGE
from utils.results import DEMOGRAPHICS, TESTS
from utils.ui import apply_theme, hero, polish

st.set_page_config(page_title="Demographic Analysis", page_icon="🌿", layout="wide")
apply_theme()
hero("Demographic Analysis", "Reported respondent profile and demographic relationships")
st.info("The manuscript summary provides selected demographic counts and percentages. Full respondent-level charts require the original survey export.")
st.dataframe(DEMOGRAPHICS, use_container_width=True, hide_index=True)
st.subheader("Demographic significance tests")
fig = px.bar(TESTS, x="Factor", y="p-value", color="Result",
             color_discrete_map={"Significant": GREEN, "Not significant": SAGE},
             title="Reported p-values by demographic factor")
fig.add_hline(y=.05, line_dash="dash", line_color="#D97735",
              annotation_text="Significance threshold (0.05)")
fig.update_yaxes(title="p-value", rangemode="tozero")
st.plotly_chart(polish(fig), use_container_width=True)
st.caption("Occupation (p = 0.0076) and distance (p = 0.0005) were reported as significant. Age, education, and gender were not significant.")
