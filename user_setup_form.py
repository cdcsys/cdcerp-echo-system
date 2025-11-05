import streamlit as st
import psycopg2
from datetime import datetime
import hashlib

st.title("User Setup")

username = st.text_input("Username")
password = st.text_input("Password", type="password")
full_name = st.text_input("Full Name")
email = st.text_input("Email")
phone = st.text_input("Phone")
role = st.selectbox("Role", ["Admin", "Allocator", "Inspector", "Viewer"])
language = st.selectbox("Language Preference", ["English", "Afrikaans", "Zulu", "Xhosa"])
active = st.checkbox("Is Active?", value=True)
created_at = datetime.now()

if st.button("Create User"):
    try:
        password_hash = hashlib.sha256(password.encode()).hexdigest()
        conn = psycopg2.connect(
            host="localhost",
            database="cdc_erp",
            user="your_username",
            password="your_password"
        )
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO users (username, password_hash, full_name, email, phone, role, language, active, created_at)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """, (username, password_hash, full_name, email, phone, role, language, active, created_at))
        conn.commit()
        cur.close()
        conn.close()
        st.success("User created successfully!")
    except Exception as e:
        st.error(f"Error creating user: {e}")
