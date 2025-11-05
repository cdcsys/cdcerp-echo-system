import streamlit as st

st.title("CDCERP Echo System – Form Switcher")

# Simulated session role (replace with actual session logic)
role = st.session_state.get("role", "Viewer")

# Role-based visibility
form_options = {
    "Admin": ["Settings", "Customer Ledger", "Supplier Ledger", "Stock Entry", "Labour Allocation", "Inspection"],
    "Allocator": ["Labour Allocation", "Customer Ledger"],
    "Inspector": ["Inspection", "Stock Entry"],
    "Viewer": ["Customer Ledger", "Supplier Ledger"]
}

visible_forms = form_options.get(role, [])

selected_form = st.selectbox("Select a Form", visible_forms)

st.write(f"🔄 You selected: **{selected_form}**")
st.info("Form preview logic will load here based on selection.")
