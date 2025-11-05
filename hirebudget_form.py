import streamlit as st
import psycopg2

st.title("HireBudget Entry Form")

number = st.text_input("Budget Reference Number")
branch = st.text_input("Branch")

st.subheader("Monthly Budgeted Units")
months = ["P1", "P2", "P3", "P4", "P5", "P6", "P7", "P8", "P9", "P10", "P11", "P12"]
monthly_units = {m: st.number_input(f"{m} Units", min_value=0.0) for m in months}

st.subheader("Monthly Cost and Sales")
monthly_costs = {f"{m}_COST": st.number_input(f"{m} Cost", min_value=0.0) for m in months}
monthly_sales = {f"{m}_SALES": st.number_input(f"{m} Sales", min_value=0.0) for m in months}

if st.button("Save HireBudget"):
    try:
        conn = psycopg2.connect(
            host="localhost",
            database="cdc_erp",
            user="your_username",
            password="your_password"
        )
        cur = conn.cursor()
        cur.execute(f"""
            INSERT INTO hirebudget (
                number, branch,
                {','.join(months)},
                {','.join(monthly_costs.keys())},
                {','.join(monthly_sales.keys())}
            ) VALUES (
                %s, %s,
                {','.join(['%s'] * len(months))},
                {','.join(['%s'] * len(monthly_costs))},
                {','.join(['%s'] * len(monthly_sales))}
            )
        """, (
            number, branch,
            *monthly_units.values(),
            *monthly_costs.values(),
            *monthly_sales.values()
        ))
        conn.commit()
        cur.close()
        conn.close()
        st.success("HireBudget entry saved successfully!")
    except Exception as e:
        st.error(f"Error saving HireBudget: {e}")
