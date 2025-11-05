import streamlit as st
from datetime import datetime

st.title("Supplier Ledger Entry")

# Basic fields
supplier = st.text_input("Supplier Name")
invoice_no = st.text_input("Invoice Number")
invoice_date = st.date_input("Invoice Date", value=datetime.today())
amount = st.number_input("Invoice Amount", min_value=0.0, step=0.01)
vat = st.number_input("VAT Amount", min_value=0.0, step=0.01)
paid = st.checkbox("Paid")
payment_date = st.date_input("Payment Date", value=datetime.today()) if paid else None
comments = st.text_area("Comments")

# Submit
if st.button("Submit"):
    st.success("Ledger entry submitted successfully!")
    st.write({
        "Supplier": supplier,
        "Invoice Number": invoice_no,
        "Invoice Date": invoice_date,
        "Amount": amount,
        "VAT": vat,
        "Paid": paid,
        "Payment Date": payment_date,
        "Comments": comments
    })
