
import streamlit as st

st.set_page_config(
    page_title="Spell Checker",
    page_icon="📝"
)

st.title("📝 Smart Spell Checker")

st.subheader("Welcome to Spell Checker App")

text = st.text_area("Enter your paragraph:")

if st.button("Check Spelling"):
    st.success("Your application is working!")

    st.write("Your entered text:", text)
