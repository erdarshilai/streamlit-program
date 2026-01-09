import streamlit as st
st.set_page_config(page_title="hello streamlit",page_icon=" ",layout="centered")
st.title("welcome to streamlit")
st.header("this is a header")
st.subheader("this is a subheader")
st.text("st.text() is used for simple fixed-width text.")
st.write("st.write() is more flexible and can display text,numbers,dataframes,etc.")
st.markdown("**st.markdown()** lets you use _markdown_ for **rich text**.")
code_example="""def add(a,b):return a+b result=add(5,7) print(result)"""
st.code(code_example,language="python")
st.title("welcome to streamlit again")
st.title("welcome to streamlit again")
st.title("welcome to streamlit again")