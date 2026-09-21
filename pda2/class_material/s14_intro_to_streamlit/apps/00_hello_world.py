"""
00 - Hello World
Run with: streamlit run apps/00_hello_world.py
"""

import streamlit as st

st.title("Hello, Streamlit!")
st.write("This is my first Streamlit app.")

name = st.text_input("What is your name?")

if name:
    st.write(f"Welcome, **{name}**! 🎉")
