import streamlit as st
import subprocess
import os
from datetime import datetime

st.set_page_config(page_title="CDCERP Echo Launcher", layout="centered")

st.title("🧱 CDCERP Echo Launcher")
st.markdown("Click the button below to launch all modules instantly.")

# Define modules and their placeholder Python files
modules = {
    "User Form": "user_form.py",
    "Login Form": "login_form.py",
    "Customer Ledger": "customer_ledger.py",
    "Supplier Form": "supplier_form.py",
    "Inspection Form": "inspection_form.py",
    "Hire Budget": "hirebudget.py"
}

# Create placeholder .py files if missing
for filename in modules.values():
    if not os.path.exists(filename):
        with open(filename, "w") as f:
            f.write(f"import streamlit as st\nst.title('{filename.replace('.py','').replace('_',' ').title()}')\nst.write('This is a placeholder module.')")

# One-click launch button
if st.button("▶️ Launch All Modules"):
    for name, filename in modules.items():
        subprocess.Popen(["python", filename], shell=True)
        with open("feedback_log.txt", "a") as log:
            log.write(f"[{datetime.now()}] Launched: {name} ({filename})\n")

# Show recent launches
st.markdown("---")
st.subheader("📈 Recent Launches")
if os.path.exists("feedback_log.txt"):
    with open("feedback_log.txt", "r") as log:
        lines = log.readlines()
        recent = lines[-5:] if len(lines) >= 5 else lines
        for entry in recent:
            st.text(entry.strip())
else:
    st.text("No launches recorded yet.")
