import streamlit as st
import pandas as pd
from sqlalchemy import create_engine
import plotly.express as px

st.set_page_config(page_title="Cricket Analytics", page_icon="🏏", layout="wide")

engine = create_engine("mysql+pymysql://root:admin123@localhost/project_dev")

# ── Custom CSS ─────────────────────────────────────────────────
st.markdown("""
<style>
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}

.page-header {
    background: #1e3a5f;
    padding: 1.5rem 2rem;
    border-radius: 12px;
    margin-bottom: 1.5rem;
    display: flex;
    align-items: center;
    justify-content: space-between;
}
.page-header h1 { color: #ffffff; font-size: 1.6rem; font-weight: 700; margin: 0; }
.page-header p  { color: #93c5fd; font-size: 13px; margin: 4px 0 0; }
.query-count {
    background: #3b82f6; color: #fff;
    padding: 6px 16px; border-radius: 20px;
    font-size: 13px; font-weight: 600;
}

.level-row { display: flex; gap: 8px; margin-bottom: 1.2rem; flex-wrap: wrap; }
.level-tag {
    padding: 4px 14px; border-radius: 20px;
    font-size: 12px; font-weight: 600; border: 1.5px solid;
    cursor: pointer;
}
.easy   { background: #dcfce7; color: #166534; border-color: #86efac; }
.medium { background: #fef9c3; color: #854d0e; border-color: #fde047; }
.hard   { background: #fee2e2; color: #991b1b; border-color: #fca5a5; }

.selected-box {
    background: #eff6ff; border: 1.5px solid #3b82f6;
    border-radius: 12px; padding: 1rem 1.25rem; margin-bottom: 1.2rem;
}
.selected-box .q-title { font-size: 15px; font-weight: 700; color: #1e40af; margin-bottom: 4px; }
.selected-box .q-desc  { font-size: 13px; color: #3b82f6; }
.selected-box .q-level {
    display: inline-block; font-size: 11px; font-weight: 700;
    padding: 2px 10px; border-radius: 10px; margin-top: 6px;
}
.lv-easy   { background: #dcfce7; color: #166534; }
.lv-medium { background: #fef9c3; color: #854d0e; }
.lv-hard   { background: #fee2e2; color: #991b1b; }

.metric-row { display: flex; gap: 10px; margin-bottom: 1.2rem; }
.metric { flex: 1; background: #f8fafc; border: 1px solid #e2e8f0;
          border-radius: 10px; padding: 0.8rem; text-align: center; }
.metric-num  { font-size: 1.4rem; font-weight: 700; color: #1e3a5f; }
.metric-lbl  { font-size: 11px; color: #64748b; margin-top: 2px; }
</style>
""", unsafe_allow_html=True)

# ── Query Config ───────────────────────────────────────────────
queries = {
    "Q1: Indian Players": {
        "query": "SELECT name, role, bat_style, bowl_style FROM project_dev.final_indian_players_df",
        "description": "All players representing India with their role and playing styles",
        "chart_type": "bar", "chart_x": "role", "chart_y": None,
        "chart_title": "Indian Players by Role", "level": "Easy"
    },
    "Q2: Recent Matches": {
        "query": "SELECT team1_name, team2_name, venue_ground, venue_city, state_title, start_date FROM recent_seven_matches LIMIT 7",
        "description": "Matches played in the last few days",
        "chart_type": "none", "level": "Easy"
    },
    "Q3: Top ODI Run Scorers": {
        "query": "SELECT DISTINCT player, matches, runs, avg, centuries FROM project_dev.`top_batsmen.head(10)` ORDER BY runs DESC LIMIT 10",
        "description": "Top 10 highest run scorers in ODI cricket",
        "chart_type": "bar", "chart_x": "player", "chart_y": "runs",
        "chart_title": "Top 10 ODI Run Scorers", "level": "Easy"
    },
    "Q4: Large Venues": {
        "query": "SELECT venue_name, city, country, capacity FROM project_dev.large_venues WHERE capacity > 25000 ORDER BY capacity DESC LIMIT 10",
        "description": "Cricket venues with capacity over 25,000 spectators",
        "chart_type": "bar", "chart_x": "venue_name", "chart_y": "capacity",
        "chart_title": "Top 10 Cricket Venues by Capacity", "level": "Easy"
    },
    "Q5: Team Wins": {
        "query": "SELECT team_name, total_wins FROM project_dev.team_wins ORDER BY total_wins DESC",
        "description": "Total match wins per cricket team",
        "chart_type": "bar", "chart_x": "team_name", "chart_y": "total_wins",
        "chart_title": "Team Win Count", "level": "Easy"
    },
    "Q6: Player Roles": {
        "query": "SELECT role, player_count FROM project_dev.player_role_count",
        "description": "Count of players in each playing role",
        "chart_type": "pie", "chart_x": "role", "chart_y": "player_count",
        "chart_title": "Players by Role", "level": "Easy"
    },
    "Q7: Highest Scores by Format": {
        "query": "SELECT format, highest_score FROM project_dev.format_highest_scores ORDER BY highest_score DESC",
        "description": "Highest individual batting score in each cricket format",
        "chart_type": "bar", "chart_x": "format", "chart_y": "highest_score",
        "chart_title": "Highest Score by Format", "level": "Easy"
    },
    "Q8: 2024 Series": {
        "query": "SELECT series_name, host_country, match_type, start_date, total_days_planned FROM project_dev.series_2024_final ORDER BY start_date DESC",
        "description": "All cricket series that started in 2024",
        "chart_type": "none", "level": "Easy"
    },
    "Q9: All-rounder Stats": {
        "query": "SELECT playe_name, total_runs, total_wickets, format FROM project_dev.final_allrounder_stats",
        "description": "All-rounder players with 1000+ runs and 50+ wickets",
        "chart_type": "bar", "chart_x": "format", "chart_y": "total_runs",
        "chart_title": "All-rounder Stats by Format", "level": "Medium"
    },
    "Q10: Last 20 Matches": {
        "query": "SELECT description, team1, team2, winning_team, victory_margin, victory_type, venue FROM project_dev.match_results",
        "description": "Details of the last 20 completed matches",
        "chart_type": "none", "level": "Medium"
    },
    "Q11: Player Format Comparison": {
        "query": "SELECT player_name, Test_runs, ODI_runs, T20_runs, overall_batting_average FROM project_dev.player_format_comparison",
        "description": "Player runs compared across Test, ODI and T20 formats",
        "chart_type": "bar", "chart_x": "player_name", "chart_y": "overall_batting_average",
        "chart_title": "Player Batting Average by Format", "level": "Medium"
    },
    "Q12: Home vs Away": {
        "query": "SELECT team, home_away, wins FROM project_dev.team_home_away_performance",
        "description": "Team win counts at home versus away venues",
        "chart_type": "bar", "chart_x": "team", "chart_y": "wins",
        "chart_title": "Home vs Away Wins", "level": "Medium"
    },
    "Q13: Partnerships 100+": {
        "query": "SELECT batting_team, player1, player1_runs, player2, player2_runs, combined_runs, innings FROM project_dev.batting_partnerships WHERE combined_runs >= 100 ORDER BY combined_runs DESC",
        "description": "Batting partnerships where combined runs exceeded 100",
        "chart_type": "bar", "chart_x": "player1", "chart_y": "combined_runs",
        "chart_title": "Top Batting Partnerships", "level": "Medium"
    },
    "Q14: Bowling at Venues": {
        "query": "SELECT bowler, venue, city, matches_played, total_wickets, avg_economy FROM project_dev.bowling_venue_performance ORDER BY total_wickets DESC",
        "description": "Bowler performance broken down by venue",
        "chart_type": "bar", "chart_x": "bowler", "chart_y": "total_wickets",
        "chart_title": "Wickets by Bowler at Venues", "level": "Medium"
    },
    "Q15: Close Match Performers": {
        "query": "SELECT player, total_close_matches, avg_runs, total_runs, wins_when_batted FROM project_dev.player_close_match_performance ORDER BY avg_runs DESC LIMIT 20",
        "description": "Players who perform best in closely contested matches",
        "chart_type": "bar", "chart_x": "player", "chart_y": "avg_runs",
        "chart_title": "Avg Runs in Close Matches", "level": "Medium"
    },
    "Q16: Yearly Performance": {
        "query": "SELECT player, year, matches_played, avg_runs, avg_strike_rate FROM project_dev.player_yearly_batting_performance ORDER BY year DESC, avg_runs DESC",
        "description": "Player batting average and strike rate tracked year by year",
        "chart_type": "line", "chart_x": "year", "chart_y": "avg_runs",
        "chart_title": "Avg Runs Trend by Year", "level": "Medium"
    },
    "Q17: Toss Advantage": {
        "query": "SELECT * FROM project_dev.toss_advantage_analysis",
        "description": "Does winning the toss give teams an advantage in winning matches?",
        "chart_type": "pie", "chart_x": "toss_decision", "chart_y": "win_percentage",
        "chart_title": "Toss Win % by Decision", "level": "Medium"
    },
    "Q18: Economical Bowlers": {
        "query": "SELECT player_name, total_matches, total_wickets, overall_economy FROM project_dev.economical_bowlers ORDER BY overall_economy ASC",
        "description": "Most economical bowlers in limited-overs cricket",
        "chart_type": "bar", "chart_x": "player_name", "chart_y": "overall_economy",
        "chart_title": "Bowler Economy Rates", "level": "Medium"
    },
    "Q19: Batting Consistency": {
        "query": "SELECT player, innings_played, avg_runs, runs_std FROM project_dev.player_batting_consistency ORDER BY runs_std ASC LIMIT 20",
        "description": "Most consistent batsmen — lower standard deviation means more consistent",
        "chart_type": "bar", "chart_x": "player", "chart_y": "runs_std",
        "chart_title": "Batting Consistency (Lower = Better)", "level": "Hard"
    },
    "Q20: Player Performance Ranking": {
        "query": "SELECT player_id, player_name, format, batting_points, bowling_points, total_score, `rank` FROM project_dev.player_performance_ranking_final ORDER BY `rank` ASC",
        "description": "Comprehensive player rankings using batting and bowling weighted scores",
        "chart_type": "bar", "chart_x": "player_name", "chart_y": "total_score",
        "chart_title": "Performance Rankings by Format", "level": "Hard"
    },
    "Q21: Overall Performance Ranking": {
        "query": "SELECT rank_no, player_id, player_name, total_score, batting_points, bowling_points, fielding_points FROM project_dev.performance_ranking_q21 ORDER BY rank_no ASC",
        "description": "Extended rankings including fielding performance points",
        "chart_type": "bar", "chart_x": "player_name", "chart_y": "total_score",
        "chart_title": "Player Rankings by Total Score", "level": "Hard"
    },
    "Q22: Head to Head": {
        "query": "SELECT team_pair, total_matches, wins_a, wins_b, win_pct_a, win_pct_b, avg_margin_a, avg_margin_b FROM project_dev.h2h_analysis ORDER BY total_matches DESC",
        "description": "Head-to-head records between teams with win percentages",
        "chart_type": "bar", "chart_x": "team_pair", "chart_y": "win_pct_a",
        "chart_title": "Win % in H2H Matchups", "level": "Hard"
    },
    "Q23: Player Form": {
        "query": "SELECT player, avg_last5, avg_last10, form_diff, sr_trend, fifties_plus, consistency, form_category FROM project_dev.player_form_analysis ORDER BY avg_last5 DESC",
        "description": "Recent form analysis — Excellent, Good, Average or Poor Form",
        "chart_type": "pie", "chart_x": "form_category", "chart_y": None,
        "chart_title": "Player Form Distribution", "level": "Hard"
    },
    "Q24: Partnership Analysis": {
        "query": "SELECT pair, total_partnerships, avg_partnership_runs, highest_partnership, fifty_plus_partnerships, success_rate FROM project_dev.batting_partnership_ranking ORDER BY success_rate DESC",
        "description": "Best batting pair combinations ranked by success rate",
        "chart_type": "bar", "chart_x": "pair", "chart_y": "avg_partnership_runs",
        "chart_title": "Average Partnership Runs", "level": "Hard"
    },
    "Q25: Player Career Phase": {
        "query": "SELECT player, total_quarters, Runs_Slope, SR_Slope, Best_Quarter, worst_Quarter, Career_Phase FROM project_dev.player_career_phase_df ORDER BY Runs_Slope DESC",
        "description": "Career phase classification — Ascending, Declining or Stable",
        "chart_type": "bar", "chart_x": "player", "chart_y": "Runs_Slope",
        "chart_title": "Player Career Phase Overview", "level": "Hard"
    },
}

LEVEL_COLORS = {"Easy": "🟢", "Medium": "🟡", "Hard": "🔴"}

# ── Page Header ────────────────────────────────────────────────
st.markdown("""
<div class="page-header">
  <div>
    <h1>🏏 Cricket SQL Analytics</h1>
    <p>25 queries across Easy, Medium and Hard levels</p>
  </div>
  <span class="query-count">25 Queries</span>
</div>
""", unsafe_allow_html=True)

# ── Level Tags ─────────────────────────────────────────────────
st.markdown("""
<div class="level-row">
  <span class="level-tag easy">🟢 Easy — Q1 to Q8</span>
  <span class="level-tag medium">🟡 Medium — Q9 to Q18</span>
  <span class="level-tag hard">🔴 Hard — Q19 to Q25</span>
</div>
""", unsafe_allow_html=True)

# ── Metrics ────────────────────────────────────────────────────
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Queries", "25")
col2.metric("Easy", "8")
col3.metric("Medium", "10")
col4.metric("Hard", "7")

st.divider()

# ── Dropdown ───────────────────────────────────────────────────
options = ["— Select a query to begin —"] + list(queries.keys())
selected = st.selectbox(
    "Select a query",
    options,
    format_func=lambda x: x if x == "— Select a query to begin —"
    else f"{LEVEL_COLORS[queries[x]['level']]}  {x}"
)

if selected == "— Select a query to begin —":
    st.info("Select a query from the dropdown above. Queries are grouped by difficulty level.")
    st.stop()

info = queries[selected]
level = info["level"]
lv_class = {"Easy": "lv-easy", "Medium": "lv-medium", "Hard": "lv-hard"}[level]

# ── Selected Query Info ────────────────────────────────────────
st.markdown(f"""
<div class="selected-box">
  <div class="q-title">{selected}</div>
  <div class="q-desc">{info['description']}</div>
  <span class="q-level {lv_class}">{LEVEL_COLORS[level]} {level}</span>
</div>
""", unsafe_allow_html=True)

# ── Run Query ──────────────────────────────────────────────────
try:
    df = pd.read_sql(info["query"], engine)

    col_a, col_b = st.columns([3, 1])
    with col_a:
        st.markdown(f"**{len(df)} rows returned**")
    with col_b:
        st.download_button(
            "Download CSV",
            df.to_csv(index=False),
            file_name=f"{selected.replace(': ', '_')}.csv",
            mime="text/csv"
        )

    st.dataframe(df, use_container_width=True, height=300)

    # ── Chart ──────────────────────────────────────────────────
    if info["chart_type"] == "bar":
        y_col = info.get("chart_y") or [c for c in df.columns if c != info["chart_x"]][0]
        colors = px.colors.qualitative.Set2
        chart = px.bar(
            df, x=info["chart_x"], y=y_col,
            color=info["chart_x"],
            title=info["chart_title"],
            text=y_col,
            color_discrete_sequence=colors
        )
        chart.update_traces(texttemplate="%{text:.2s}", textposition="outside")
        chart.update_layout(
            showlegend=False,
            xaxis_tickangle=-40,
            plot_bgcolor="white",
            paper_bgcolor="white",
            font=dict(family="Arial", size=12),
            title_font_size=16,
            margin=dict(t=50, b=80)
        )
        chart.update_xaxes(showgrid=False)
        chart.update_yaxes(showgrid=True, gridcolor="#f1f5f9")
        st.plotly_chart(chart, use_container_width=True)

    elif info["chart_type"] == "pie":
        y_col = info.get("chart_y")
        chart = px.pie(
            df, names=info["chart_x"], values=y_col,
            title=info["chart_title"],
            color_discrete_sequence=px.colors.qualitative.Set2,
            hole=0.35
        )
        chart.update_traces(textposition="inside", textinfo="percent+label")
        chart.update_layout(
            font=dict(family="Arial", size=12),
            title_font_size=16
        )
        st.plotly_chart(chart, use_container_width=True)

    elif info["chart_type"] == "line":
        y_col = info.get("chart_y")
        chart = px.line(
            df, x=info["chart_x"], y=y_col,
            title=info["chart_title"],
            markers=True,
            color_discrete_sequence=["#3b82f6"]
        )
        chart.update_layout(
            plot_bgcolor="white",
            paper_bgcolor="white",
            font=dict(family="Arial", size=12),
            title_font_size=16,
            xaxis_tickangle=-40
        )
        chart.update_xaxes(showgrid=False)
        chart.update_yaxes(showgrid=True, gridcolor="#f1f5f9")
        st.plotly_chart(chart, use_container_width=True)

except Exception as e:
    st.error(f"Database error: {e}")