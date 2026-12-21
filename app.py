from pathlib import Path
import streamlit as st

# Set browser tab title and use the full page width
st.set_page_config(
    page_title='Pylog Sentinel',
    layout='wide',
)

# Main dashboard header
st.title('Pylog Sentinel')
st.caption('Authentication log analysis dashboard')

# Folder where main.py saves generated JSON reports
REPORTS_DIR = Path('reports')

# Stop early if the reports folder does not exist yet
if not REPORTS_DIR.exists():
    st.warning('Folder `reports/` not found.')
    st.stop()

# Find all .json reports and sort newest first (matches YYYY-MM-DD_HH-MM-SS naming)
report_files = sorted(REPORTS_DIR.glob('*.json'), reverse=True)

# Stop early if the folder contains no JSON reports
if not report_files:
    st.warning('No reports files found in `reports/`.')
    st.stop()

# Temporary check to verify detected files and sorting order
file_names = []
for file in report_files:
    file_names.append(file.name)

st.write(file_names)