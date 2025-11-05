import streamlit as st
import psycopg2
from datetime import datetime

st.title("HireHeader Entry Form")

# Contract Info
st.subheader("Contract Details")
contractno = st.number_input("Contract Number", min_value=1)
company = st.text_input("Company")
contractstart = st.date_input("Contract Start")
contractend = st.date_input("Contract End")
type_ = st.text_input("Contract Type")
jobno = st.number_input("Job Number", min_value=0)

# Customer Info
st.subheader("Customer Details")
acct = st.text_input("Customer Account")
custorder = st.text_input("Customer Order")
caddress1 = st.text_input("Customer Address Line 1")
caddress2 = st.text_input("Customer Address Line 2")
cpcode = st.text_input("Customer Postal Code")
ccontact = st.text_area("Customer Contact")

# Delivery Info
st.subheader("Delivery Details")
daddress1 = st.text_input("Delivery Address Line 1")
daddress2 = st.text_input("Delivery Address Line 2")
dpcode = st.text_input("Delivery Postal Code")
ddate = st.date_input("Delivery Date")
ddistance = st.number_input("Delivery Distance (km)", min_value=0.0)
dcost = st.number_input("Delivery Cost", min_value=0.0)
dcontact = st.text_area("Delivery Contact")
dropoffpoint = st.text_input("Drop-off Point")

# Driver Info
st.subheader("Driver Details")
drivername = st.text_input("Driver Name")
driver_idno = st.text_input("Driver ID")
driver_lic = st.text_input("Driver License")
license_exp = st.date_input("License Expiry")
drivermobileno = st.text_input("Driver Mobile")

# Financials
st.subheader("Financials")
amount = st.number_input("Amount", min_value=0.0)
payment = st.number_input("Payment", min_value=0.0)
balance = st.number_input("Balance", min_value=0.0)
deposit = st.number_input("Deposit", min_value=0.0)
discount = st.number_input("Discount", min_value=0.0)
gst = st.number_input("GST", min_value=0.0)
vatincl = st.checkbox("VAT Included")
paid = st.checkbox("Paid")
completed = st.checkbox("Completed")
printed = st.checkbox("Printed")
mbilling = st.checkbox("Multi Billing")
displayquote = st.checkbox("Display Quote")

# Meta
st.subheader("Meta")
comments = st.text_area("Comments")
rep = st.text_input("Sales Rep")
branch = st.text_input("Branch")
department = st.text_input("Department")
division = st.text_input("Division")
email = st.text_input("Email")
telno = st.text_input("Telephone")
cellno = st.text_input("Cellphone")
username = "system_user"  # Replace with session user later
trtime = datetime.now()

# Submit
if st.button("Submit HireHeader"):
    try:
        conn = psycopg2.connect(
            host="localhost",
            database="cdc_erp",
            user="your_username",
            password="your_password"
        )
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO hireheader (
                contractno, company, contractstart, contractend, type_, jobno,
                acct, custorder, caddress1, caddress2, cpcode, ccontact,
                daddress1, daddress2, dpcode, ddate, ddistance, dcost, dcontact, dropoffpoint,
                drivername, driver_idno, driver_lic, license_exp, drivermobileno,
                amount, payment, balance, deposit, discount, gst,
                vatincl, paid, completed, printed, mbilling, displayquote,
                comments, rep, branch, department, division, email, telno, cellno,
                username, trtime
            ) VALUES (%s, %s, %s, %s, %s, %s,
                      %s, %s, %s, %s, %s, %s,
                      %s, %s, %s, %s, %s, %s, %s, %s,
                      %s, %s, %s, %s, %s,
                      %s, %s, %s, %s, %s, %s,
                      %s, %s, %s, %s, %s, %s,
                      %s, %s, %s, %s, %s, %s, %s, %s,
                      %s, %s)
        """, (
            contractno, company, contractstart, contractend, type_, jobno,
            acct, custorder, caddress1, caddress2, cpcode, ccontact,
            daddress1, daddress2, dpcode, ddate, ddistance, dcost, dcontact, dropoffpoint,
            drivername, driver_idno, driver_lic, license_exp, drivermobileno,
            amount, payment, balance, deposit, discount, gst,
            int(vatincl), int(paid), int(completed), int(printed), int(mbilling), int(displayquote),
            comments, rep, branch, department, division, email, telno, cellno,
            username, trtime
        ))
        conn.commit()
        cur.close()
        conn.close()
        st.success("HireHeader entry saved successfully!")
    except Exception as e:
        st.error(f"Error saving HireHeader: {e}")
