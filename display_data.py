import streamlit as st 
import pandas as pd 
st.title("Displaying Data in Streamlit") 
data = { "Student": ["A", "B", "C", "D"], "Marks": [85, 92, 76, 88], "Passed": [True, True, True, True] } 
df = pd.DataFrame(data) 
st.subheader("st.dataframe (Interactive)") 
st.dataframe(df) 
st.subheader("st.table (Static)") 
st.table(df) 
st.subheader("st.json (Structured JSON)") 
st.json(data)