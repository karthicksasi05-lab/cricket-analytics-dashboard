import streamlit as st

st.set_page_config(page_title="About", page_icon="🏏", layout="wide")

st.title("Cricket Analytics Dashboard")
st.subheader("Karthick Sasikumar | HCL GUVI")

st.divider()

st.markdown("## Project Overview")
st.markdown("""
A comprehensive cricket analytics platform that integrates live data from the 
Cricbuzz API with a MySQL database to deliver real-time match updates, 
deep player statistics, SQL-driven analytics, and full CRUD data management.
""")

st.divider()

st.markdown("## Objectives")
st.markdown("""
- Fetch and display live cricket match data using the Cricbuzz API
- Perform SQL-based analytics on player and team performance
- Build an interactive Streamlit dashboard with charts and filters
- Implement CRUD operations on duplicate tables for safe data management
""")

st.divider()

st.markdown("## Tech Stack")
st.table({
    "Technology": ["Python", "Streamlit", "MySQL", "SQLAlchemy", "Cricbuzz API", "Plotly", "Pandas"],
    "Purpose": ["Core language", "Web UI", "Database", "ORM", "Live match data", "Charts", "Data processing"]
})

st.divider()

st.markdown("## Pages")
st.table({
    "Page": ["Home", "Live Matches", "Player Stats", "SQL Analytics", "CRUD Operations", "About"],
    "Description": [
        "Project overview and navigation",
        "Real-time scores from Cricbuzz API",
        "13 player-focused SQL queries",
        "12 trend and insight queries",
        "Insert, Update, Delete, Reset on 6 tables",
        "Project details and tech stack"
    ]
})

st.divider()

st.markdown("## Query Summary")
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Queries", "25")
col2.metric("Formats Covered", "3")
col3.metric("Players Tracked", "1000+")
col4.metric("CRUD Tables", "6")

st.divider()

st.markdown("*Built using Streamlit, MySQL, Plotly and Cricbuzz API*")