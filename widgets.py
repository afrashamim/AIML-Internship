import streamlit as st
# Button
if st.button("Click Me"):
    st.write("Button clicked!")
# Checkbox
agree = st.checkbox("I agree")
if agree:
    st.write("✅You agreed!")
# Radio buttons
choice = st.radio("Choose one:", ["Option 1", "Option 2"])
st.write("You selected:", choice)
# Selectbox
option = st.selectbox("Pick a number:", [1, 2, 3, 4, 5])
st.write("Your number is:", option)
# Slider
value = st.slider("Select a range", 0, 100, 25)
st.write("Slider value:", value)