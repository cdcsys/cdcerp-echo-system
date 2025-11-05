import streamlit as st
from datetime import datetime

st.title("Inspection Photo Upload")

# Basic fields
username = st.text_input("Username")
jobno = st.selectbox("Job Number", ["1001", "1002", "1003"])
location = st.text_input("Inspection Location")
date = st.date_input("Date", value=datetime.today())
comments = st.text_area("Inspection Notes")

# Photo upload
photos = st.file_uploader("Upload Inspection Photos", type=["jpg", "jpeg", "png"], accept_multiple_files=True)

# Submit
if st.button("Submit"):
    st.success("Inspection submitted successfully!")
    st.write({
        "Username": username,
        "Job Number": jobno,
        "Location": location,
        "Date": date,
        "Comments": comments,
        "Photos Uploaded": len(photos) if photos else 0
    })
