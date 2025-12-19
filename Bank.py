import streamlit as st
st.title("account login")
account number=st.number_input("ENTER ACCOUNT NUMBER")
name=st.text_input("ENTER NAME")
dob=st.date_input("ENTER DOB")
services=st.selectbox(["SELECT SERVICES","CHECKBALANCE","DEPOSIT","WITHDRAW"])
gender=st.radio("SELECT GENDER",["M","F","O"])
if st.button("SUBMIT"):
    st.write("ACCOUNT NO,[account no]")
    st.write("NAME,[name]")
    st.write("DOB,[dob]")
    st.write("SERVICES,[services]")
    st.write("GENDER,[gender]")

    
