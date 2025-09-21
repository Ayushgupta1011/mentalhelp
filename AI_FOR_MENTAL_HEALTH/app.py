import streamlit as st
from chatgpt_api import chat_with_gpt
from mood_tracker import mood_response
from breathing import breathing_exercise
from resources import get_resources
from journal import save_journal

st.set_page_config(page_title="Youth Mental Health Bot", page_icon="🧠", layout="centered")

st.title("🧠Youth Mental Health Companion")
st.markdown("Welcome! Choose a wellness tool below:")

option = st.sidebar.selectbox("Choose an activity", ["Chat", "Mood Tracker", "Breathing", "Resources", "Journal"])

if option == "Chat":
    user_input = st.text_input("Talk to me:")
    if user_input:
        response = chat_with_gpt(user_input)
        st.markdown(f"**Bot:** {response}")

elif option == "Mood Tracker":
    mood = st.selectbox("How are you feeling?", ["Happy", "Sad", "Anxious", "Stressed", "Okay"])
    if st.button("Submit Mood"):
        st.success(mood_response(mood))

elif option == "Breathing":
    st.markdown("Let's do a calming breathing exercise:")
    for step in breathing_exercise():
        st.write(step)

elif option == "Resources":
    st.markdown("🌐 Mental Health Resources:")
    for name, url in get_resources().items():
        st.markdown(f"- [{name}]({url})")

elif option == "Journal":
    entry = st.text_area("Write your thoughts:")
    if st.button("Save Entry"):
        st.success(save_journal(entry))
