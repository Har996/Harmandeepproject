import streamlit as st 
import pandas as pd
import numpy as np
import pickle
import base64

def get_binary_file_downloader_html(df):
    csv = df.to_csv(index=False)
    b64 = base64.b64encode(csv.encode()).decode()
    href = f'<a href="data:file/csv;base64,{b64}" download="predictions.csv">Download Predictions CSV</a>'
    return href

st.title("Heart Disease Predictor")
tab1,tab2,tab3 = st.tabs({'Predict', 'Bulk Predict', 'Model Information'})

# (content omitted for brevity, original code should be here)
