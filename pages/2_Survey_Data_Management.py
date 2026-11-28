import streamlit as st, pandas as pd
from utils.data_loader import load_uploaded_file
from utils.data_cleaning import quality_report,clean_data
from utils.page_common import download_df
st.title('Survey Data Management')
upload=st.file_uploader('Upload survey dataset',type=['csv','xlsx','xls'],key='survey_upload')
if upload:
 try:
  df=load_uploaded_file(upload); st.session_state.raw_df=df.copy(); st.session_state.source_name=upload.name; st.session_state.pop('clean_df',None)
  st.success(f'Loaded {upload.name}: {len(df):,} rows × {len(df.columns)} columns.')
 except Exception as e: st.error(f'Could not read file: {e}')
if 'raw_df' in st.session_state:
 raw=st.session_state.raw_df; st.subheader('Uploaded dataset'); st.dataframe(raw.head(30),use_container_width=True)
 x,y,z=st.columns(3); x.metric('Rows',len(raw)); y.metric('Columns',len(raw.columns)); z.metric('Duplicate rows',int(raw.duplicated().sum()))
 st.subheader('Column profile'); st.dataframe(quality_report(raw),use_container_width=True)
 st.subheader('Cleaning controls')
 trim=st.checkbox('Trim leading/trailing whitespace in text fields',True); dup=st.checkbox('Remove exact duplicate rows',False); missing=st.selectbox('Missing-value handling',['Keep missing','Fill numeric median / categorical mode','Drop rows with any missing value'])
 if st.button('Apply selected cleaning',type='primary'):
  cleaned,summary=clean_data(raw,trim,dup,missing); st.session_state.clean_df=cleaned; st.session_state.clean_summary=summary; st.success(f"Cleaning applied. Rows: {summary['rows_before']} → {summary['rows_after']}.")
 df=st.session_state.get('clean_df',raw)
 if 'clean_summary' in st.session_state: st.json(st.session_state.clean_summary)
 st.subheader('Active dataset'); st.dataframe(df.head(30),use_container_width=True); download_df(df,'Download active dataset','cleaned_survey_data.csv')
 if st.button('Reset to original uploaded data'): st.session_state.pop('clean_df',None); st.session_state.pop('clean_summary',None); st.rerun()
 st.caption('No rows are removed or missing values imputed unless you explicitly select and apply those actions.')
else: st.info('Choose a CSV, XLSX, or XLS file above. No default or fabricated survey dataset is included.')
