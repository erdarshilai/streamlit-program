import streamlit as st 
st.title("Media Display Demo") 
st.subheader("Image Example") 
st.image( "laptop.jpg", use_container_width=True ) 
st.subheader("Audio Example") #-- “Supported Formats - .mp3, .wav, .ogg” 
st.audio("sound.mp3") 
st.subheader("Video Example") #-- “Supported Formats - .mp4, .webm, .ogv” 
st.video("view.mp4")