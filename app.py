import streamlit as st
import joblib

model = joblib.load("student_model.pkl")

st.title("Student Pass/Fail Predictor")

study = st.number_input("Study Hours")
sleep = st.number_input("Sleep Hours")
attendance = st.number_input("Attendance %")

if st.button("Predict"):

    prediction = model.predict([[study, sleep, attendance]])

    if prediction[0] == 1:
        st.success("Student will PASS")
    else:
        st.error("Student will FAIL")