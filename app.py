import streamlit as st

st.title("This is first interface for deploying Models")
st.header("Prediction Model")

inpt=st.number_input("Enter you age",min_value=2,value=21)
btn=st.button("Predict")
