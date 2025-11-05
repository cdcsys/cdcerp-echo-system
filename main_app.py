import streamlit as st
import os

# Optional: Load environment variables for PostgreSQL and overlays
PG_HOST = os.getenv("PG_HOST", "localhost")
PG_PORT = os.getenv("PG_PORT", "5432")
PG_USER = os.getenv("PG_USER", "postgres")
PG_PASS = os.getenv("PG_PASS", "")
PG_DB = os.getenv("PG_DB", "cdcerp_db")
LANG = os.getenv("OVERLAY_LANG", "en")

# Placeholder for multilingual overlays
def _(label):
    return label  # Replace with overlay lookup if needed

# Role selection (for testing)
role = st.sidebar.selectbox("Select Role", ["Contributor", "Supervisor", "Developer"])

st.title("CDCERP Echo System")

# Tabbed layout
tabs = st.tabs(["⚙️ Settings", "👥 Customers", "🧾 Suppliers", "📦 Inventory", "💰 Financials"])

# ⚙️ SETTINGS TAB
with tabs[0]:
    st.header(_("System Settings"))
    st.text_input(_("Company Name"))
    st.text_input(_("VAT Number"))
    st.text_input(_("Default Currency"))
    st.selectbox(_("Enable VAT"), ["Yes", "No"])
    st.selectbox(_("Enable Multilingual"), ["Yes", "No"])
    st.selectbox(_("Enable Licensing"), ["Yes", "No"])
    st.text_area(_("Notes"))

# 👥 CUSTOMERS TAB
with tabs[1]:
    st.header(_("Customer Form"))
    col1, col2 = st.columns(2)
    with col1:
        st.text_input(_("Account Number"))
        st.text_input(_("Name"))
        st.text_input(_("Address 1"))
        st.text_input(_("Address 2"))
        st.text_input(_("City"))
        st.text_input(_("Postal Code"))
        st.text_input(_("Contact Person"))
        st.text_input(_("Telephone"))
        st.text_input(_("Email"))
    with col2:
        st.selectbox(_("Terms"), ["30 Days", "COD", "Custom"])
        st.text_input(_("Credit Limit"))
        st.selectbox(_("VAT Type"), ["Standard", "Zero Rated", "Exempt"])
        st.text_input(_("Category"))
        st.text_input(_("Salesperson"))
        st.file_uploader(_("Upload ID / Proof of Address"))
        st.text_area(_("Notes"))

# 🧾 SUPPLIERS TAB
with tabs[2]:
    st.header(_("Supplier Form"))
    col1, col2 = st.columns(2)
    with col1:
        st.text_input(_("Supplier Code"))
        st.text_input(_("Name"))
        st.text_input(_("Address 1"))
        st.text_input(_("Address 2"))
        st.text_input(_("City"))
        st.text_input(_("Postal Code"))
        st.text_input(_("Contact Person"))
        st.text_input(_("Telephone"))
        st.text_input(_("Email"))
    with col2:
        st.selectbox(_("Terms"), ["30 Days", "COD", "Custom"])
        st.text_input(_("Credit Limit"))
        st.selectbox(_("VAT Type"), ["Standard", "Zero Rated", "Exempt"])
        st.text_input(_("Category"))
        st.text_input(_("Buyer"))
        st.file_uploader(_("Upload Supplier Docs"))
        st.text_area(_("Notes"))

# 📦 INVENTORY TAB
with tabs[3]:
    st.header(_("Inventory Form"))
    col1, col2 = st.columns(2)
    with col1:
        st.text_input(_("Stock Code"))
        st.text_input(_("Description"))
        st.text_input(_("Category"))
        st.text_input(_("Unit of Measure"))
        st.text_input(_("Cost Price"))
        st.text_input(_("Selling Price"))
        st.text_input(_("Reorder Level"))
    with col2:
        st.selectbox(_("VAT Type"), ["Standard", "Zero Rated", "Exempt"])
        st.selectbox(_("Stock Type"), ["Raw Material", "Finished Good", "Service"])
        st.text_input(_("Location"))
        st.text_input(_("Bin Number"))
        st.file_uploader(_("Upload Product Image"))
        st.text_area(_("Notes"))

# 💰 FINANCIALS TAB
with tabs[4]:
    st.header(_("GL Account Form"))
    col1, col2 = st.columns(2)
    with col1:
        st.text_input(_("Account Number"))
        st.text_input(_("Name"))
        st.selectbox(_("Type"), ["Asset", "Liability", "Income", "Expense"])
        st.text_input(_("Level"))
        st.selectbox(_("Posting Account"), ["Yes", "No"])
        st.selectbox(_("Non-Cash"), ["Yes", "No"])
        st.selectbox(_("VAT Account"), ["Yes", "No"])
    with col2:
        st.text_input(_("Category 1"))
        st.text_input(_("Category 2"))
        st.text_input(_("Category 3"))
        st.text_input(_("Financial Category"))
        st.text_input(_("Cost Code"))
        st.text_input(_("Pastel Ref"))
        st.text_area(_("Notes"))

# Optional: Developer-only debug info
if role == "Developer":
    st.sidebar.subheader("🔧 Developer Tools")
    st.sidebar.write("PostgreSQL Host:", PG_HOST)
    st.sidebar.write("Database:", PG_DB)
    st.sidebar.write("Overlay Language:", LANG)
