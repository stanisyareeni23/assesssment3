import streamlit as st

st.title("Registration Form")

with st.form("registration_form"):
    name = st.text_input("Enter your name")
    email = st.text_input("Enter your email")
    age = st.number_input("Enter your age")
    submit = st.form_submit_button("submitted")
if submit:
    if email.endswith("@gmail.com"):
        st.success("Valid")
    else:
        st.error("Invalid")


