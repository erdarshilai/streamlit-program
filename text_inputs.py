import streamlit as st
st.title("text Input Demo")
name=st.text_input("enter your name:")
comments=st.text_area("any comments or feedback?")
st.write("**Live inputs:**")
if name:
    st.write(f"hello,**{name}**")
if comments:
    st.write("your comments")
    st.write(comments)
age=st.number_input("enter your age:",min_value=0,max_value=100,value=25)
rating=st.slider("rate this session(1-10):",min_value=1,max_value=10,value=7)
st.write(f"your age:{age}")
st.write(f"your rating:{rating}/10")
st.title("selection widgets Demo")
course=st.selectbox("select course:",["DAA","CN","TE-I","EEF"])
prefered_days=st.multiselect("days lectures",["monday","tuesday"])