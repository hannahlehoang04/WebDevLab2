import streamlit as st
import pandas as pd
import os

st.set_page_config(
    page_title="Survey",
)

st.title("data collection survey")
st.write("fill out the form to add data")

with st.form("survey_form"):
    category_input = st.text_input("enter a subject:")
    value_input = st.text_input("enter study hours:")
    submitted = st.form_submit_button("Submit Data")

    if submitted:
        if category_input.strip() and value_input.strip():
            new_data = {
                'Category': [category_input.strip()],
                'Value': [value_input.strip()]
            }
            
            new_df = pd.DataFrame(new_data)
            
            if os.path.exists('data.csv') and os.path.getsize('data.csv') > 0:
                new_df.to_csv('data.csv', mode='a', header=False, index=False)
            else:
                new_df.to_csv('data.csv', mode='w', header=True, index=False)
            
            st.success("submitted!")

st.divider()
st.header("current Data in CSV")

if os.path.exists('data.csv') and os.path.getsize('data.csv') > 0:
    current_data_df = pd.read_csv('data.csv')
    st.dataframe(current_data_df)