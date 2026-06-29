import streamlit as st
import pandas as pd
from sqlalchemy import create_engine
import plotly.express as px



# -------------------------
# Database Connection
# -------------------------

engine = create_engine(
    "mysql+pymysql://root:admin123@localhost/project_dev"
)


# -------------------------
# Your Queries
# -------------------------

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
    "Q3: Top 10 ODI Batsmen": {
    "query": """
        SELECT player, matches, runs, avg, centuries
        FROM project_dev.`top_batsmen.head(10)`
        ORDER BY runs DESC
    """,
    "description": "Top 10 ODI batsmen ranked by runs",
    "chart_type": "bar",
    "chart_x": "palyer",
    "chart_title": "Top 10 ODI Batsmen by Runs"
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
    "description": "Total wins per cricket team",
    "chart_type": "bar",
    "chart_x": "team_name",
    "chart_title": "Total Wins by Team"
},
    "Q6: Player Role Count": {
        "query": """
            SELECT role, player_count
            FROM project_dev.player_role_count
        """,
        "description": "Number of players in each role",
        "chart_type": "pie",
        "chart_x": "role",
        "chart_title": "Player Distribution by Role"
    },
    "Q7: Format Highest Scores": {
        "query": """
            SELECT format, highest_score
            FROM project_dev.format_highest_scores
    """,
        "description": "Highest individual scores per format",
        "chart_type": "bar",
        "chart_x": "format",
        "chart_y": "highest_score",
        "chart_title": "Highest Scores by Format"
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
    "Q10: Last 20 Matches": {
        "query": """
            SELECT description, team1, team2, winning_team,
                   victory_margin, victory_type, venue
            FROM project_dev.match_results
        """,
        "description": "Last 20 completed matches",
        "chart_type": "none"
    },
    "Q11: Player Format Comparison": {
        "query": """
            SELECT  player_name, Test_runs, ODI_runs,
                   T20_runs, overall_batting_average
            FROM project_dev.player_format_comparison
        """,
        "description": "Player runs and average across Test, ODI, T20",
        "chart_type": "bar",
        "chart_x": "player_name",
        "chart_y": "overall_batting_average",
        "chart_title": "Player Runs by Format"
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
    "Q17: Toss Advantage": {
        "query": """
            SELECT * FROM project_dev.toss_advantage_analysis
        """,
        "description": "Does winning toss help win match?",
        "chart_type": "pie",
        "chart_x": "toss_decision",
        "chart_y": "win_percentage",
        "chart_title": "Toss Win % by Decision"
    },
    "Q18: Economical Bowlers": {
        "query": """
            SELECT player_name, total_matches, total_wickets, overall_economy
            FROM project_dev.economical_bowlers
        """,
        "description": "Most economical bowlers ranked by economy rate",
        "chart_type": "bar",
        "chart_x": "player_name",
        "chart_title": "Bowler Economy Rates"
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
            SELECT player_name, format, batting_points,
                   bowling_points, total_score, rank
            FROM project_dev.player_performance_ranking_final
        """,
        "description": "Final player performance rankings with batting and bowling points",
        "chart_type": "bar",
        "chart_x": "format",
        "chart_title": "Performance Rankings by Format"
    },
    "Q21: Performance overall Ranking ": {
        "query": """
            SELECT rank_no, player_id, player_name, total_score,
                   batting_points, bowling_points, fielding_points
            FROM project_dev.performance_ranking_q21
        """,
        "description": "Extended performance ranking with fielding points included",
        "chart_type": "bar",
        "chart_x": "player_name",
        "chart_title": "Player Rankings by Total Score"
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
    "Q23: Player Form": {
        "query": """
            SELECT player, avg_last5, avg_last10,
                   form_diff, sr_trend,
                   fifties_plus, consistency,
                   form_category
            FROM project_dev.player_form_analysis
            ORDER BY avg_last5 DESC
        """,
        "description": "Recent player form categories",
        "chart_type": "pie",
        "chart_x": "form_category",
        "chart_y": None,
        "chart_title": "Player Form Distribution"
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
    "Q25: Player Career Phase": {
    "query": """
        SELECT player, total_quarters, Runs_Slope, SR_Slope,
               Best_Quarter, worst_Quarter, Career_Phase
        FROM project_dev.player_career_phase_df
        ORDER BY Runs_Slope DESC
    """,
    "description": "Player career phase analysis with run and strike rate slopes",
    "chart_type": "bar",
    "chart_x": "player",
    "chart_title": "Player Career Phase Overview"
},
}
