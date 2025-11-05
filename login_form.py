import streamlit as st
import psycopg2
import hashlib

st.title("CDCERP Echo System Login")

# Session state
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.username = ""

# Login form
if not st.session_state.logged_in:
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        try:
            conn = psycopg2.connect(
                host="localhost",
                database="cdc_erp",
                user="your_username",
                password="your_password"
            )
            cur = conn.cursor()
            cur.execute("SELECT password_hash, role FROM users WHERE username = %s AND active = TRUE", (username,))
            result = cur.fetchone()
            cur.close()
            conn.close()

            if result:
                stored_hash, role = result
                input_hash = hashlib.sha256(password.encode()).hexdigest()
                if input_hash == stored_hash:
                    st.session_state.logged_in = True
                    st.session_state.username = username
                    st.session_state.role = role
                    st.success(f"Welcome, {username}!")
                else:
                    st.error("Incorrect password.")
            else:
                st.error("User not found or inactive.")
        except Exception as e:
            st.error(f"Login error: {e}")
else:
    st.write(f"Logged in as: {st.session_state.username} ({st.session_state.role})")
