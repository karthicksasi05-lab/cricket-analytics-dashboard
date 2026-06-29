import streamlit as st
import pandas as pd
from sqlalchemy import create_engine
import plotly.express as px

engine = create_engine("mysql+pymysql://root:admin123@localhost/project_dev")

queries = {
    "Q2: Recent Matches": {
        "query": """
            SELECT team1_name, team2_name, venue_ground,
                   venue_city, state_title, start_date
            FROM recent_seven_matches
            LIMIT 7
        """,
        "description": "Matches played in last few days",
        "chart_type": "none"
    },
    "Q4: Large Venues": {
        "query": """
            SELECT venue_name, city, country, capacity
            FROM project_dev.large_venues
            WHERE capacity > 25000
            ORDER BY capacity DESC LIMIT 10
        """,
        "description": "Venues with capacity > 25,000",
        "chart_type": "bar",
        "chart_x": "venue_name",
        "chart_y": "capacity",
        "chart_title": "Top 10 Cricket Venues by Capacity"
    },
    "Q5: Team Wins": {
        "query": """
            SELECT team_name, total_wins
            FROM project_dev.team_wins
            ORDER BY total_wins DESC
        """,
        "description": "Total wins per team",
        "chart_type": "bar",
        "chart_x": "team_name",
        "chart_y": "total_wins",
        "chart_title": "Team Win Count"
    },
    "Q7: Highest Scores by Format": {
        "query": """
            SELECT format, highest_score
            FROM project_dev.format_highest_scores
            ORDER BY highest_score DESC
        """,
        "description": "Highest individual score per format",
        "chart_type": "bar",
        "chart_x": "format",
        "chart_y": "highest_score",
        "chart_title": "Highest Score by Format"
    },
    "Q8: 2024 Series": {
        "query": """
            SELECT series_name, host_country, match_type,
                   start_date, total_days_planned
            FROM project_dev.series_2024_final
            ORDER BY start_date DESC
        """,
        "description": "All series started in 2024",
        "chart_type": "none"
    },
    "Q10: Last 20 Matches": {
        "query": """
            SELECT description, team1, team2, winning_team,
                   victory_margin, victory_type, venue
            FROM project_dev.match_results
        """,
        "description": "Last 20 completed matches",
        "chart_type": "none"
    },
    "Q12: Home vs Away": {
        "query": """
            SELECT team, home_away, wins
            FROM project_dev.team_home_away_performance
        """,
        "description": "Team performance home vs away",
        "chart_type": "bar",
        "chart_x": "team",
        "chart_y": "wins",
        "chart_title": "Home vs Away Wins"
    },
    "Q14: Bowling at Venues": {
        "query": """
            SELECT bowler, venue, city, matches_played,
                   total_wickets, avg_economy
            FROM project_dev.bowling_venue_performance
            ORDER BY total_wickets DESC
        """,
        "description": "Bowling performance at different venues",
        "chart_type": "bar",
        "chart_x": "bowler",
        "chart_y": "total_wickets",
        "chart_title": "Wickets by Bowler at Venues"
    },
    "Q17: Toss Advantage": {
        "query": """
            SELECT * FROM project_dev.toss_advantage_analysis
        """,
        "description": "Does winning toss help win match?",
        "chart_type": "pie",
        "chart_x": "toss_decision",
        "chart_title": "Toss Win % by Decision"
    },
    "Q18: Economical Bowlers": {
        "query": """
            SELECT player_name, total_matches, total_wickets, overall_economy
            FROM project_dev.economical_bowlers
            ORDER BY overall_economy ASC
        """,
        "description": "Most economical bowlers ranked by economy rate",
        "chart_type": "bar",
        "chart_x": "player_name",
        "chart_y": "overall_economy",
        "chart_title": "Bowler Economy Rates"
    },
    "Q22: Head to Head": {
        "query": """
            SELECT team_pair, total_matches,
                   wins_a, wins_b,
                   win_pct_a, win_pct_b,
                   avg_margin_a, avg_margin_b
            FROM project_dev.h2h_analysis
            ORDER BY total_matches DESC
        """,
        "description": "Head to head team records",
        "chart_type": "bar",
        "chart_x": "team_pair",
        "chart_y": "win_pct_a",
        "chart_title": "Win % in H2H Matchups"
    },
    "Q24: Partnership Analysis": {
        "query": """
            SELECT pair, total_partnerships, avg_partnership_runs,
                   highest_partnership, fifty_plus_partnerships,
                   success_rate
            FROM project_dev.batting_partnership_ranking
            ORDER BY success_rate DESC
        """,
        "description": "Best batting partnerships",
        "chart_type": "bar",
        "chart_x": "pair",
        "chart_y": "avg_partnership_runs",
        "chart_title": "Average Partnership Runs"
    },
}

# ── UI ─────────────────────────────────────────────────────────
st.title("📊 SQL Analytics")

options = ["— Select a query —"] + list(queries.keys())
selected = st.selectbox("Select Query", options)

if selected == "— Select a query —":
    st.info("👆 Please select a query from the dropdown above to view results.")
    st.stop()

info = queries[selected]
st.info(info["description"])

try:
    df = pd.read_sql(info["query"], engine)
    st.subheader(selected)
    st.dataframe(df, use_container_width=True)

    if info["chart_type"] == "bar":
        chart = px.bar(df, x=info["chart_x"], title=info["chart_title"])
        st.plotly_chart(chart, use_container_width=True)

    elif info["chart_type"] == "pie":
        chart = px.pie(df, names=info["chart_x"], title=info["chart_title"])
        st.plotly_chart(chart, use_container_width=True)

    elif info["chart_type"] == "line":
        chart = px.line(df, x=info["chart_x"], y=info.get("chart_y"),
                        title=info["chart_title"])
        st.plotly_chart(chart, use_container_width=True)

except Exception as e:
    st.error(f"Database Error: {e}")