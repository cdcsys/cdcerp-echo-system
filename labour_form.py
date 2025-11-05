import streamlit as st
from datetime import datetime

st.title("Labour Allocation Form")

username = st.text_input("Username")
jobno = st.selectbox("Job Number", ["1001", "1002", "1003"])
lineno = st.selectbox("Line Number", ["1", "2", "3"])
labourtype = st.selectbox("Labour Type", ["ELEC", "PLUM", "PAINT"])
date = st.date_input("Date", value=datetime.today())
start_time = st.time_input("Start Time")
hours = st.number_input("Hours Worked", min_value=0.0, step=0.25)
description = st.text_input("Task Description")
comments = st.text_area("Comments")
allocated = st.checkbox("Allocated")
returncall = st.checkbox("Return Call Needed")

if st.button("Submit"):
    st.success("Form submitted successfully!")
    st.write({
        "Username": username,
        "Job Number": jobno,
        "Line Number": lineno,
        "Labour Type": labourtype,
        "Date": date,
        "Start Time": start_time,
        "Hours": hours,
        "Description": description,
        "Comments": comments,
        "Allocated": allocated,
        "Return Call": returncall
    })
