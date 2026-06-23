import streamlit as st
#Sidebar
st.sidebar.title("Sidebar Menu")
user = st.sidebar.text_input("Enter your username")
st.sidebar.write("Welcome", user)
# Columns
col1, col2 = st.columns(2)
col1.write("This is column 1")
col2.write("This is column 2")