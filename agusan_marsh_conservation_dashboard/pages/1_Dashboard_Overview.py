import streamlit as st, pandas as pd
from utils.page_common import get_df
from utils.data_cleaning import quality_report
from config import MANUSCRIPT_CLUSTERS,MANUSCRIPT_MODELS,MANUSCRIPT_ANOVA,MANUSCRIPT_CORR
from utils.visualization import bar,pie
st.title('Dashboard Overview')
df=get_df()
if df is None:
 st.info('Upload a survey dataset on **Survey Data Management**. No respondent-level figures are generated until data is uploaded.')
else:
 q=quality_report(df); a,b,c,d=st.columns(4); a.metric('Respondents',f'{len(df):,}'); b.metric('Variables',len(df.columns)); c.metric('Missing cells',int(df.isna().sum().sum())); d.metric('Duplicate rows',int(df.duplicated().sum()))
 st.subheader('Dataset preview'); st.dataframe(df.head(10),use_container_width=True)
 st.subheader('Data quality'); st.dataframe(q,use_container_width=True)
 st.caption('The charts and metrics above describe the currently uploaded dataset.')
st.divider(); st.subheader('Manuscript-reported reference results')
st.caption('These are historical values transcribed from the supplied manuscript, not results calculated from the current upload.')
a,b=st.columns(2); a.plotly_chart(pie(pd.DataFrame(MANUSCRIPT_CLUSTERS),'Cluster','Respondents','Manuscript cluster distribution'),use_container_width=True); b.plotly_chart(bar(pd.DataFrame(MANUSCRIPT_MODELS),'Model','Accuracy','Manuscript model accuracy'),use_container_width=True)
st.write('Reported primary cluster solution: 3 behavioral groups; silhouette score 0.1149. A separate four-cluster analysis is also discussed in the manuscript and is not substituted for this primary three-cluster benchmark.')
