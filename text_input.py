import streamlit as st 
st.title("Text Input Demo") 
name = st.text_input("Enter your name:") 
comments = st.text_area("Any comments or feedback?") 
st.write("**Live Output:**") 
if name: 
    st.write(f"Hello, **{name}** ") 
if comments: 
    st.write("Your comments:") 
    st.write(comments)

import streamlit as st 
st.title("Number Input & Slider Demo")
age = st.number_input("Enter your age:", min_value=0, max_value=100,value=25) 
rating = st.slider("Rate this session (1–10):", min_value=1, max_value=10, value=7)
st.write(f"Your age: {age}") 
st.write(f"You rated this workshop: {rating}/10")
st.title("Selection Widgets Demo") 
course = st.selectbox( "Select Course:", ["DAA", "CN", "TE-I", "EEF"] ) 
preferred_days = st.multiselect( "Preferred Days for Extra Lectures", ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"] )
delivery_mode = st.radio("Preferred Delivery Mode:", ["Offline", "Online", "Hybrid"] ) 
subscribe = st.checkbox("Subscribe to course updates?") 
st.write("---") 
st.write(f"**Course:** {course}") 
st.write(f"**Preferred Days:** {', '.join(preferred_days) if preferred_days else 'None'}") 
st.write(f"**Delivery Mode:** {delivery_mode}") 
st.write(f"**Subscribed:** {'Yes' if subscribe else 'No'}")
