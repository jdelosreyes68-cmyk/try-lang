import streamlit as st
import plotly.express as px
from utils.config import GREEN
from utils.results import CORRELATIONS, FEATURES
from utils.ui import apply_theme, hero, polish

st.set_page_config(page_title="Participation Factors", page_icon="🌿", layout="wide")
apply_theme()
hero("Participation Factors", "Reported relationships and feature importance")
left, right = st.columns(2)
with left:
    fig = px.bar(CORRELATIONS, x="Relationship", y="Correlation",
                 color="Correlation", color_continuous_scale=["#DDEFE4", GREEN],
                 text="Correlation", title="Correlation with participation")
    fig.update_traces(texttemplate="%{text:.3f}", textposition="outside")
    fig.update_yaxes(range=[0,.5])
    st.plotly_chart(polish(fig, 390), use_container_width=True)
with right:
    fig = px.bar(FEATURES.sort_values("Importance"), x="Importance", y="Feature",
                 orientation="h", color="Importance",
                 color_continuous_scale=["#DDEFE4", GREEN], text="Importance",
                 title="Reported Random Forest feature importance")
    fig.update_traces(texttemplate="%{text:.4f}", textposition="outside")
    st.plotly_chart(polish(fig, 390), use_container_width=True)
st.warning("Participation Score appears among the important features for a participation prediction task. Verify the original feature list and target construction for possible target leakage before interpreting this as a deployable prediction model.")
