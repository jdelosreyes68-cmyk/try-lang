import streamlit as st
import pandas as pd
import plotly.express as px
from utils.config import PALETTE
from utils.ui import apply_theme, hero, polish

st.set_page_config(page_title="Community Insights", page_icon="🌿", layout="wide")
apply_theme()
hero("Community Insights", "Themes from open-ended responses and practical conservation directions")
themes = pd.DataFrame({
    "Reported concern": ["Improper waste disposal / garbage", "Water pollution",
                         "Illegal fishing / overfishing", "Cutting trees / habitat damage",
                         "Lack of awareness / information"],
    "Theme group": ["Waste and pollution", "Waste and pollution", "Illegal activities",
                    "Habitat protection", "Participation and awareness"]
})
fig = px.bar(themes, x="Reported concern", y=[1]*len(themes),
             color="Reported concern", color_discrete_sequence=PALETTE,
             title="Issues identified in the manuscript discussion")
fig.update_yaxes(visible=False, title="")
fig.update_layout(showlegend=False)
st.plotly_chart(polish(fig, 360), use_container_width=True)
st.caption("Themes are displayed as categories only. The manuscript summary does not provide response-frequency counts, so no frequency ranking is claimed.")
st.subheader("Suggested action areas")
actions = [
    ("Waste management", "Improve waste disposal practices, provide accessible bins, and conduct community clean-up drives."),
    ("Illegal fishing and resource protection", "Strengthen community monitoring and enforcement of sanctuary rules."),
    ("Environmental awareness", "Provide locally accessible information sessions and school/community activities."),
    ("Participation barriers", "Consider activity schedules, transportation access, practical support, and livelihood constraints.")
]
for title, desc in actions:
    with st.expander(title, expanded=True):
        st.write(desc)
