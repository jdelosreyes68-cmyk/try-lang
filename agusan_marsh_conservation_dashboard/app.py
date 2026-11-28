import streamlit as st
from config import APP_TITLE,APP_SUBTITLE
st.set_page_config(page_title=APP_TITLE,page_icon='🌿',layout='wide',initial_sidebar_state='expanded')
st.markdown(open('assets/style.css',encoding='utf-8').read(),unsafe_allow_html=True)
st.title('🌿 '+APP_TITLE)
st.subheader(APP_SUBTITLE)
st.markdown('A manuscript-aligned workspace for survey data quality, demographic assessment, behavioral clustering, prediction, statistical testing, and conservation planning.')
st.info('Start at **Survey Data Management** in the sidebar to upload a CSV, XLSX, or XLS survey dataset. Uploaded data is held in this Streamlit session and shared across pages.')
st.markdown('### Research workflow')
cols=st.columns(4)
for c,(n,t) in zip(cols,[('01','Upload & validate'),('02','Assess constructs'),('03','Cluster & predict'),('04','Report & recommend')]):
    c.metric(n,t)
st.markdown('### Manuscript alignment')
st.write('Study: *Clustering and Predictive Analysis of Community Conservation Behavior Toward Agusan Marsh Wildlife Sanctuary Using Survey-Based Data Mining*. The manuscript describes a survey of 159 respondents in San Marcos/Bunawan, Agusan del Sur. The live dashboard does not preload or fabricate respondent records.')
st.warning('Platform note: the manuscript identifies Microsoft Power BI as its dashboard platform. This deliverable implements the requested workflow in Streamlit; it is not a Power BI (.pbix) file.')
if 'raw_df' not in st.session_state: st.caption('No dataset is currently loaded. Use the Survey Data Management page to begin.')
else: st.success(f"Current session dataset: {len(st.session_state.raw_df):,} rows × {len(st.session_state.raw_df.columns):,} columns.")
