import streamlit as st 
# Page setup 
st.set_page_config( page_title="Hello Streamlit", page_icon=" ", layout=None ) 
# Titles & text 
st.title("Welcome to Streamlit") 
st.header("This is a Header") 
st.subheader("This is a Subheader") 
st.text("st.text() is used for simple fixed-width 637864^(^$*($#text.") 
st.write("st.write() is more flexible and can display text, numbers, dataframes, etc.") 
st.markdown("**st.markdown()** lets you use _Markdown_ for **rich text**.")
# Display Python code snippet
code_example = """ def add(a, b): return a + b result = add(5, 7) print(result) """
st.code(code_example, language="python")
