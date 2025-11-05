@echo off
echo Launching CDCERP Echo System Forms...

start "" python -m streamlit run "C:\CDC-ERP\settings_form.py"
start "" python -m streamlit run "C:\CDC-ERP\customer_form.py"
start "" python -m streamlit run "C:\CDC-ERP\supplier_form.py"
start "" python -m streamlit run "C:\CDC-ERP\stock_form.py"
start "" python -m streamlit run "C:\CDC-ERP\hireheader_form.py"
start "" python -m streamlit run "C:\CDC-ERP\hirerates_form.py"
start "" python -m streamlit run "C:\CDC-ERP\hirebudget_form.py"
start "" python -m streamlit run "C:\CDC-ERP\defaults_form.py"
start "" python -m streamlit run "C:\CDC-ERP\jobseekers_form.py"
