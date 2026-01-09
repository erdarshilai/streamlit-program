import streamlit as st 
from datetime import date, time 
import pandas as pd 
st.title("Date, Time & File Uploader Demo") 
exam_date = st.date_input("Select Exam Date:", value=date.today()) 
start_time = st.time_input("Exam Start Time:", value=time(9, 0)) 
uploaded_file = st.file_uploader("Upload CSV file with student marks", type=["csv"]) 
st.write(f"Selected exam date: {exam_date}") 
st.write(f"Exam start time: {start_time}") 
if uploaded_file is not None: 
    st.success("File uploaded successfully!") 
    st.write("File name:", uploaded_file.name) 
    st.write("File type:", uploaded_file.type)

import streamlit as st 
import pandas as pd
st.title("Button & Download Demo") 
if st.button("Click to Generate Sample Marks Data"): 
    df = pd.DataFrame({ "Enrollment No": [1, 2, 3, 4], "Marks": [78, 85, 69, 92] }) 
    st.write("Generated Data:") 
    st.dataframe(df)
    csv = df.to_csv(index=False).encode("utf-8") 
    st.download_button( label="Download as CSV", data=csv, file_name="sample_marks.csv", mime="text/csv" )