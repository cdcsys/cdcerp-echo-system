@echo off
REM === CDCERP Echo System Launcher ===
REM Launches main_app.py with PostgreSQL and multilingual overlays

cd /d C:\CDC-ERP

REM Activate Python environment (if needed)
REM call venv\Scripts\activate

REM Set environment variables for PostgreSQL and overlays
set PG_HOST=localhost
set PG_PORT=5432
set PG_USER=postgres
set PG_PASS=your_password_here
set PG_DB=cdcerp_db
set OVERLAY_LANG=en

REM Launch the app
python -m streamlit run main_app.py

REM Optional: log launch time
echo CDCERP Echo System launched at %DATE% %TIME% >> launch_log.txt
