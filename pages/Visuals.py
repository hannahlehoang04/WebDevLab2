import streamlit as st
import pandas as pd
import json
import os

st.set_page_config(
    page_title="Visualizations",
)

st.title("data visualizations")
st.write("displays graphs based on the collected data.")

if 'chart_type' not in st.session_state:
    st.session_state.chart_type = 'bar'

csv_data = None
if os.path.exists('data.csv') and os.path.getsize('data.csv') > 0:
    csv_data = pd.read_csv('data.csv')

json_data = None
if os.path.exists('data.json'):
    with open('data.json', 'r') as f:
        json_data = json.load(f)

st.divider()
st.header("graphs")

st.subheader("study Hours Distribution by Subject")
st.write("static bar chart")

if json_data:
    subjects = [item['subject'] for item in json_data['data_points']]
    hours = [item['hours'] for item in json_data['data_points']]
    
    static_df = pd.DataFrame({
        'Subject': subjects,
        'Hours': hours
    })
    
    st.bar_chart(static_df.set_index('Subject'))

st.subheader("interactive study houts")
st.write("chart that allows you to change chart types.")

if json_data:
    col1, col2 = st.columns(2)
    
    with col1:
        chart_type = st.selectbox(
            "Choose Chart Type:",
            options=['bar', 'line', 'area'],
            key='chart_type_selector'
        )
    
    with col2:
        max_hours = max([item['hours'] for item in json_data['data_points']])
        hour_filter = st.slider(
            "Filter by Hours (minimum):",
            min_value=0,
            max_value=max_hours,
            value=0,
            key='hour_filter'
        )
    
    filtered_data = [item for item in json_data['data_points'] if item['hours'] >= hour_filter]
    
    if filtered_data:
        filtered_df = pd.DataFrame(filtered_data)
        st.session_state.chart_type = chart_type
        
        if chart_type == 'bar':
            st.bar_chart(filtered_df.set_index('subject')['hours'])
        elif chart_type == 'line':
            st.line_chart(filtered_df.set_index('subject')['hours'])
        elif chart_type == 'area':
            st.area_chart(filtered_df.set_index('subject')['hours'])
        st.dataframe(filtered_df[['subject', 'hours']])
