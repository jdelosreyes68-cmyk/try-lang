import streamlit as st
import plotly.express as px
from utils.config import GREEN
from utils.results import CONSTRUCTS, CORRELATIONS
from utils.ui import apply_theme, hero, polish

st.set_page_config(page_title="Conservation Assessment", page_icon="🌿", layout="wide")
apply_theme()
hero("Conservation Assessment", "Awareness, attitudes, ecological behavior, and participation")
fig = px.bar(CONSTRUCTS.sort_values("Mean score"), x="Mean score", y="Construct",
             orientation="h", color="Mean score",
             color_continuous_scale=["#DDEFE4", GREEN], text="Mean score",
             title="Average construct scores")
fig.update_traces(texttemplate="%{text:.2f}", textposition="outside")
fig.update_xaxes(range=[0,5], title="Mean score")
st.plotly_chart(polish(fig, 380), use_container_width=True)
st.subheader("Participation relationships")
fig = px.bar(CORRELATIONS, x="Correlation", y="Relationship", orientation="h",
             color="Correlation", color_continuous_scale=["#DDEFE4", GREEN],
             text="Correlation", title="Reported correlations with participation")
fig.update_traces(texttemplate="%{text:.3f}", textposition="outside")
fig.update_xaxes(range=[0,.5], title="Correlation coefficient")
st.plotly_chart(polish(fig, 330), use_container_width=True)
st.caption("These are aggregate values reported in the manuscript, not recalculated from the partial data excerpt.")
