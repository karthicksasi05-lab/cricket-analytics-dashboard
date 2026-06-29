"""
Live Matches Page — Cricket Analytics Dashboard
Save as: pages/1_live_matches.py
"""

import streamlit as st
import pandas as pd
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from api import get_live_matches, get_scorecard
# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title = "Live Matches — Cricket",
    page_icon  = "🔴",
    layout     = "wide"
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
    /* Main background */
    .main { background-color: #0a0f1e; }

    /* Match card */
    .match-card {
        background: linear-gradient(135deg, #1a2035 0%, #1e2d4a 100%);
        border: 1px solid #2a3f6f;
        border-radius: 12px;
        padding: 20px;
        margin-bottom: 16px;
        transition: transform 0.2s;
    }
    .match-card:hover { transform: translateY(-2px); }

    /* Live badge */
    .live-badge {
        background: #e63946;
        color: white;
        padding: 3px 10px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 1px;
        display: inline-block;
        animation: pulse 1.5s infinite;
    }
    @keyframes pulse {
        0%   { opacity: 1; }
        50%  { opacity: 0.6; }
        100% { opacity: 1; }
    }

    /* Team names */
    .team-name {
        font-size: 22px;
        font-weight: 700;
        color: #e8f4fd;
        letter-spacing: 0.5px;
    }

    /* VS divider */
    .vs-text {
        font-size: 14px;
        color: #6b7fa3;
        font-weight: 600;
        text-align: center;
        padding: 0 12px;
    }

    /* Status text */
    .status-text {
        color: #7ec8e3;
        font-size: 14px;
        margin-top: 8px;
    }

    /* Format badge */
    .format-badge {
        padding: 4px 12px;
        border-radius: 6px;
        font-size: 12px;
        font-weight: 700;
        display: inline-block;
    }
    .format-TEST { background: #2d4a22; color: #90ee90; }
    .format-ODI  { background: #2d3a5e; color: #87ceeb; }
    .format-T20  { background: #4a2d22; color: #ffa07a; }
    .format-T20I { background: #4a2d22; color: #ffa07a; }

    /* Venue info */
    .venue-info {
        color: #8899aa;
        font-size: 13px;
        margin-top: 6px;
    }

    /* Score table styling */
    .stDataFrame { border-radius: 8px; overflow: hidden; }

    /* Section headers */
    .section-header {
        font-size: 16px;
        font-weight: 700;
        color: #7ec8e3;
        padding: 8px 0;
        border-bottom: 1px solid #2a3f6f;
        margin-bottom: 12px;
    }

    /* Metric cards */
    .metric-box {
        background: #111827;
        border: 1px solid #2a3f6f;
        border-radius: 8px;
        padding: 12px;
        text-align: center;
    }
    .metric-label { color: #6b7fa3; font-size: 12px; margin-bottom: 4px; }
    .metric-value { color: #e8f4fd; font-size: 20px; font-weight: 700; }

    /* Top header */
    .page-header {
        background: linear-gradient(90deg, #0d1b3e 0%, #1a2f6b 50%, #0d1b3e 100%);
        padding: 24px;
        border-radius: 12px;
        margin-bottom: 24px;
        border: 1px solid #2a3f6f;
    }
    .page-title {
        font-size: 32px;
        font-weight: 800;
        color: white;
        margin: 0;
    }
    .page-subtitle {
        color: #7ec8e3;
        font-size: 14px;
        margin-top: 4px;
    }

    /* Refresh button */
    .stButton > button {
        background: #e63946;
        color: white;
        border: none;
        border-radius: 8px;
        font-weight: 600;
        padding: 8px 20px;
    }
    .stButton > button:hover { background: #c1121f; }

    /* Tabs */
    .stTabs [data-baseweb="tab"] {
        color: #6b7fa3;
        font-weight: 600;
    }
    .stTabs [aria-selected="true"] {
        color: #7ec8e3;
        border-bottom-color: #7ec8e3;
    }
</style>
""", unsafe_allow_html=True)


# ── Helper functions ──────────────────────────────────────────────────────────
def format_badge(fmt):
    fmt_upper = str(fmt).upper()
    css_class = f"format-{fmt_upper}"
    return f'<span class="format-badge {css_class}">{fmt_upper}</span>'

def get_format_color(fmt):
    colors = {
        "TEST": "#90ee90",
        "ODI" : "#87ceeb",
        "T20" : "#ffa07a",
        "T20I": "#ffa07a",
    }
    return colors.get(str(fmt).upper(), "#ffffff")

def render_batting_table(df):
    """Style and display batting scorecard"""
    if df.empty:
        st.warning("No batting data available")
        return

    display = df.copy()

    # Highlight top scorers
    def highlight_runs(val):
        try:
            v = int(val)
            if v >= 50:
                return 'background-color: #1a4a1a; color: #90ee90; font-weight: bold'
            elif v >= 30:
                return 'background-color: #2d3a1a; color: #c8e6a0'
            return ''
        except:
            return ''

    styled = display.style.map(
        highlight_runs, subset=['runs']
    ).format({
        'runs': '{:.0f}',
        'balls': '{:.0f}',
        'SR': '{:.1f}',
    })

    st.dataframe(styled, use_container_width=True, hide_index=True)

def render_bowling_table(df):
    """Style and display bowling scorecard"""
    if df.empty:
        st.warning("No bowling data available")
        return

    display = df.copy()

    def highlight_wickets(val):
        try:
            v = int(val)
            if v >= 3:
                return 'background-color: #4a1a1a; color: #ffa07a; font-weight: bold'
            elif v >= 1:
                return 'background-color: #2d2a1a; color: #ffd700'
            return ''
        except:
            return ''

    styled = display.style.map(
        highlight_wickets, subset=['wickets']
    )

    st.dataframe(styled, use_container_width=True, hide_index=True)


# ── Page Header ───────────────────────────────────────────────────────────────
st.markdown("""
<div class="page-header">
    <p class="page-title">🔴 Live Cricket Matches</p>
    <p class="page-subtitle">Real-time scores, scorecards & match updates</p>
</div>
""", unsafe_allow_html=True)

# ── Controls ──────────────────────────────────────────────────────────────────
col1, col2, col3 = st.columns([1, 1, 5])
with col1:
    refresh = st.button("🔄 Refresh")
with col2:
    auto   = st.checkbox("Auto (60s)")

# ── Fetch Data ────────────────────────────────────────────────────────────────
if refresh or 'live_df' not in st.session_state:
    with st.spinner("🔄 Fetching live matches..."):
        try:
            st.session_state.live_df = get_live_matches()
        except Exception as e:
            st.error(f"API Error: {e}")
            st.stop()

live_df = st.session_state.live_df

# ── Auto refresh ──────────────────────────────────────────────────────────────
if auto:
    import time
    st.info("⏱ Auto-refresh enabled — page will update every 60 seconds")
    time.sleep(60)
    st.session_state.live_df = get_live_matches()
    st.rerun()

# ── No matches ────────────────────────────────────────────────────────────────
if live_df.empty:
    st.markdown("""
    <div style="text-align:center; padding:60px; color:#6b7fa3;">
        <h2>🏏 No Live Matches Right Now</h2>
        <p>Check back during match hours or click Refresh</p>
    </div>
    """, unsafe_allow_html=True)
    st.stop()

# ── Summary metrics ───────────────────────────────────────────────────────────
total     = len(live_df)
formats   = live_df['format'].value_counts()
test_cnt  = formats.get('TEST', 0)
odi_cnt   = formats.get('ODI',  0)
t20_cnt   = formats.get('T20',  formats.get('T20I', 0))

st.markdown(f"""
<div style="display:flex; gap:16px; margin-bottom:24px;">
    <div class="metric-box" style="flex:1">
        <div class="metric-label">LIVE MATCHES</div>
        <div class="metric-value" style="color:#e63946">{total}</div>
    </div>
    <div class="metric-box" style="flex:1">
        <div class="metric-label">TEST</div>
        <div class="metric-value" style="color:#90ee90">{test_cnt}</div>
    </div>
    <div class="metric-box" style="flex:1">
        <div class="metric-label">ODI</div>
        <div class="metric-value" style="color:#87ceeb">{odi_cnt}</div>
    </div>
    <div class="metric-box" style="flex:1">
        <div class="metric-label">T20</div>
        <div class="metric-value" style="color:#ffa07a">{t20_cnt}</div>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# ── Match Cards ───────────────────────────────────────────────────────────────
for _, match in live_df.iterrows():
    fmt_color = get_format_color(match['format'])

    # Match card header
    st.markdown(f"""
    <div class="match-card">
        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:12px;">
            <span class="live-badge">● LIVE</span>
            {format_badge(match['format'])}
        </div>
        <div style="display:flex; align-items:center; margin-bottom:8px;">
            <span class="team-name">{match['team1']}</span>
            <span class="vs-text">VS</span>
            <span class="team-name">{match['team2']}</span>
        </div>
        <div class="status-text">📋 {match['status']}</div>
        <div class="venue-info">📍 {match['venue']}, {match['city']} &nbsp;|&nbsp; 🏆 {match['series']}</div>
    </div>
    """, unsafe_allow_html=True)

    # Scorecard expander
    with st.expander(f"📊 View Full Scorecard — {match['team1']} vs {match['team2']}"):
        if st.button(
            "🔄 Load Scorecard",
            key=f"load_{match['match_id']}"
        ):
            with st.spinner("Fetching scorecard..."):
                try:
                    bat_df, bowl_df = get_scorecard(match['match_id'])
                    st.session_state[f"bat_{match['match_id']}"] = bat_df
                    st.session_state[f"bowl_{match['match_id']}"] = bowl_df
                except Exception as e:
                    st.error(f"Could not load scorecard: {e}")

        # Show scorecard if loaded
        bat_key  = f"bat_{match['match_id']}"
        bowl_key = f"bowl_{match['match_id']}"

        if bat_key in st.session_state:
            bat_df  = st.session_state[bat_key]
            bowl_df = st.session_state[bowl_key]

            tab1, tab2 = st.tabs(["🏏 Batting", "🎯 Bowling"])

            with tab1:
                st.markdown('<div class="section-header">🏏 Batting Scorecard</div>', unsafe_allow_html=True)

                if not bat_df.empty:
                    # Group by innings
                    for inn_id in bat_df['innings'].unique():
                        inn_data = bat_df[bat_df['innings'] == inn_id]
                        team_name = inn_data['team'].iloc[0] if not inn_data.empty else ""
                        total_runs = inn_data['runs'].sum()

                        st.markdown(f"**Innings {inn_id} — {team_name}** | Total: {total_runs} runs")
                        render_batting_table(
                            inn_data[['player','runs','balls','4s','6s','SR','dismissal']]
                        )
                        st.markdown("")
                else:
                    st.warning("No batting data")

            with tab2:
                st.markdown('<div class="section-header">🎯 Bowling Scorecard</div>', unsafe_allow_html=True)

                if not bowl_df.empty:
                    for inn_id in bowl_df['innings'].unique():
                        inn_data = bowl_df[bowl_df['innings'] == inn_id]
                        team_name = inn_data['team'].iloc[0] if not inn_data.empty else ""
                        total_wkts = inn_data['wickets'].sum()

                        st.markdown(f"**Innings {inn_id} — {team_name} bowling** | Wickets: {total_wkts}")
                        render_bowling_table(
                            inn_data[['player','overs','wickets','runs','economy']]
                        )
                        st.markdown("")
                else:
                    st.warning("No bowling data")

    st.markdown("")  # spacing between cards

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("---")
st.markdown(
    f"<div style='text-align:center; color:#6b7fa3; font-size:12px;'>"
    f"Last updated: {pd.Timestamp.now().strftime('%d %b %Y, %H:%M:%S')} | "
    f"Data source: Cricbuzz API</div>",
    unsafe_allow_html=True
)