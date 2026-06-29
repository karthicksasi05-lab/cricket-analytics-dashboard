import streamlit as st
import pandas as pd
from sqlalchemy import create_engine
import plotly.express as px

engine = create_engine("mysql+pymysql://root:admin123@localhost/project_dev")

queries = {
    "Q1: Indian Players": {
        "query": """
            SELECT name, role, bat_style, bowl_style
            FROM project_dev.final_indian_players_df
        """,
        "description": "All players representing India",
        "chart_type": "bar",
        "chart_x": "role",
        "chart_title": "Indian Players by Role"
    },
    "Q3: Top ODI Run Scorers": {
        "query": """
            SELECT DISTINCT player, matches, runs, avg, centuries
            FROM project_dev.`top_batsmen.head(10)`
            ORDER BY runs DESC LIMIT 10
        """,
        "description": "Top 10 highest run scorers in ODI",
        "chart_type": "bar",
        "chart_x": "player",
        "chart_y": "runs",
        "chart_title": "Top 10 ODI Run Scorers"
    },
    "Q6: Player Roles": {
        "query": """
            SELECT role, player_count
            FROM project_dev.player_role_count
        """,
        "description": "Count of players by role",
        "chart_type": "pie",
        "chart_x": "role",
        "chart_y": "player_count",
        "chart_title": "Players by Role"
    },
    "Q9: All-rounder Stats": {
        "query": """
            SELECT playe_name, total_runs, total_wickets, format
            FROM project_dev.final_allrounder_stats
        """,
        "description": "All-rounder performance across formats",
        "chart_type": "bar",
        "chart_x": "format",
        "chart_y": "total_runs",
        "chart_title": "All-rounder Stats by Format"
    },
    "Q11: Player Format Comparison": {
        "query": """
            SELECT player_name, Test_runs, ODI_runs,
                   T20_runs, overall_batting_average
            FROM project_dev.player_format_comparison
        """,
        "description": "Player runs and average across Test, ODI, T20",
        "chart_type": "bar",
        "chart_x": "player_name",
        "chart_y": "overall_batting_average",
        "chart_title": "Player Batting Average by Format"
    },
    "Q13: Partnerships 100+": {
        "query": """
            SELECT batting_team, player1, player1_runs,
                   player2, player2_runs, combined_runs, innings
            FROM project_dev.batting_partnerships
            WHERE combined_runs >= 100
            ORDER BY combined_runs DESC
        """,
        "description": "Batting partnerships with 100+ combined runs",
        "chart_type": "bar",
        "chart_x": "player1",
        "chart_y": "combined_runs",
        "chart_title": "Top Batting Partnerships"
    },
    "Q15: Close Match Performers": {
        "query": """
            SELECT player, total_close_matches,
                   avg_runs, total_runs, wins_when_batted
            FROM project_dev.player_close_match_performance
            ORDER BY avg_runs DESC LIMIT 20
        """,
        "description": "Players who excel in close matches",
        "chart_type": "bar",
        "chart_x": "player",
        "chart_y": "avg_runs",
        "chart_title": "Avg Runs in Close Matches"
    },
    "Q16: Yearly Performance": {
        "query": """
            SELECT player, year, matches_played,
                   avg_runs, avg_strike_rate
            FROM project_dev.player_yearly_batting_performance
            ORDER BY year DESC, avg_runs DESC
        """,
        "description": "Player batting performance by year",
        "chart_type": "line",
        "chart_x": "year",
        "chart_y": "avg_runs",
        "chart_title": "Avg Runs Trend by Year"
    },
    "Q19: Batting Consistency": {
        "query": """
            SELECT player, innings_played, avg_runs, runs_std
            FROM project_dev.player_batting_consistency
            ORDER BY runs_std ASC LIMIT 20
        """,
        "description": "Most consistent batsmen by std deviation",
        "chart_type": "bar",
        "chart_x": "player",
        "chart_y": "runs_std",
        "chart_title": "Batting Consistency (Lower = Better)"
    },
    "Q20: Player Performance Ranking": {
        "query": """
            SELECT player_id, player_name, format, batting_points,
                   bowling_points, total_score, `rank`
            FROM project_dev.player_performance_ranking_final
            ORDER BY `rank` ASC
        """,
        "description": "Final player performance rankings",
        "chart_type": "bar",
        "chart_x": "player_name",
        "chart_title": "Performance Rankings by Format"
    },
    "Q21: Overall Performance Ranking": {
        "query": """
            SELECT rank_no, player_id, player_name, total_score,
                   batting_points, bowling_points, fielding_points
            FROM project_dev.performance_ranking_q21
            ORDER BY rank_no ASC
        """,
        "description": "Extended performance ranking with fielding points",
        "chart_type": "bar",
        "chart_x": "player_name",
        "chart_title": "Player Rankings by Total Score"
    },
    "Q23: Player Form": {
        "query": """
            SELECT player, avg_last5, avg_last10,
                   form_diff, sr_trend,
                   fifties_plus, consistency, form_category
            FROM project_dev.player_form_analysis
            ORDER BY avg_last5 DESC
        """,
        "description": "Recent player form categories",
        "chart_type": "pie",
        "chart_x": "form_category",
        "chart_title": "Player Form Distribution"
    },
    "Q25: Player Career Phase": {
        "query": """
            SELECT player, total_quarters, Runs_Slope, SR_Slope,
                   Best_Quarter, worst_Quarter, Career_Phase
            FROM project_dev.player_career_phase_df
            ORDER BY Runs_Slope DESC
        """,
        "description": "Player career phase analysis",
        "chart_type": "bar",
        "chart_x": "player",
        "chart_title": "Player Career Phase Overview"
    },
}

# ── UI ─────────────────────────────────────────────────────────
st.title("🏏 Player Statistics")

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