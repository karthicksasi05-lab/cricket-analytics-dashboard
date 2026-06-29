import streamlit as st
import requests

# ─────────────────────────────────────────────
# PAGE CONFIG  — remove if your app.py sets this
# ─────────────────────────────────────────────
st.set_page_config(page_title="CricStats", page_icon="🏏", layout="wide")

HEADERS = {
    "x-rapidapi-key": "bffe435f62mshba8a4da1c256050p1e071bjsn36088c52d84d",
    "x-rapidapi-host": "cricbuzz-cricket.p.rapidapi.com",
    "Content-Type": "application/json",
}

# ─────────────────────────────────────────────
# STYLING
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=Bebas+Neue&display=swap');
html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
.stApp { background-color: #0d1117; color: #e6edf3; }

.stButton > button {
    background-color: #f0c040; color: #0d1117;
    font-weight: 700; border: none; border-radius: 8px; width: 100%;
}
.stButton > button:hover { background-color: #f5d060; }

/* stat card rendered via st.container */
[data-testid="stVerticalBlock"] .stat-card-inner {
    background: #161b22;
    border: 1px solid #21262d;
    border-radius: 10px;
    padding: 0.6rem;
    text-align: center;
}
#MainMenu, footer, header { visibility: hidden; }
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# API
# ─────────────────────────────────────────────
@st.cache_data(show_spinner=False)
def search_players(name):
    r = requests.get(
        "https://cricbuzz-cricket.p.rapidapi.com/stats/v1/player/search",
        headers=HEADERS, params={"plrN": name}
    )
    r.raise_for_status()
    return r.json().get("player", [])

@st.cache_data(show_spinner=False)
def get_batting(pid):
    r = requests.get(f"https://cricbuzz-cricket.p.rapidapi.com/stats/v1/player/{pid}/batting", headers=HEADERS)
    r.raise_for_status()
    return r.json()

@st.cache_data(show_spinner=False)
def get_bowling(pid):
    r = requests.get(f"https://cricbuzz-cricket.p.rapidapi.com/stats/v1/player/{pid}/bowling", headers=HEADERS)
    r.raise_for_status()
    return r.json()


# ─────────────────────────────────────────────
# PARSER
# ─────────────────────────────────────────────
def parse_stats_table(data):
    headers = data.get("headers", [])
    rows    = data.get("values", [])
    if not headers or not rows:
        return {}
    formats = headers[1:]
    result  = {fmt: {} for fmt in formats}
    for row in rows:
        vals = row.get("values", [])
        if not vals:
            continue
        for i, fmt in enumerate(formats):
            result[fmt][vals[0]] = vals[i + 1] if i + 1 < len(vals) else "—"
    return result


# ─────────────────────────────────────────────
# STAT GRID  — pure Streamlit, no HTML divs
# ─────────────────────────────────────────────
def render_stat_grid(stats, fields):
    """Render stats as a grid of metric cards using st.columns."""
    cols_per_row = 6
    chunks = [fields[i:i+cols_per_row] for i in range(0, len(fields), cols_per_row)]
    for chunk in chunks:
        cols = st.columns(len(chunk))
        for col, (label, key) in zip(cols, chunk):
            val = stats.get(key, "—")
            if val in (None, "", "-"):
                val = "—"
            with col:
                st.markdown(
                    f"""<div style="background:#161b22;border:1px solid #21262d;border-radius:10px;
                    padding:0.7rem 0.4rem;text-align:center;margin-bottom:0.5rem;">
                    <div style="font-size:1.3rem;font-weight:700;color:#f0c040;line-height:1.1;">{val}</div>
                    <div style="font-size:0.68rem;color:#8b949e;margin-top:3px;text-transform:uppercase;
                    letter-spacing:0.05em;">{label}</div></div>""",
                    unsafe_allow_html=True
                )

def render_batting(data):
    parsed = parse_stats_table(data)
    if not parsed:
        st.info("No batting stats available.")
        return
    fields = [
        ("Mat",   "Matches"), ("Inns",  "Innings"), ("NO",    "Not Out"),
        ("Runs",  "Runs"),    ("HS",    "Highest"), ("Avg",   "Average"),
        ("BF",    "Balls"),   ("SR",    "SR"),       ("100s",  "100s"),
        ("50s",   "50s"),     ("4s",    "Fours"),    ("6s",    "Sixes"),
        ("Ducks", "Ducks"),
    ]
    for fmt, stats in parsed.items():
        st.markdown(
            f'<span style="display:inline-block;background:#21262d;border:1px solid #30363d;'
            f'border-radius:6px;padding:2px 12px;font-size:0.78rem;font-weight:700;'
            f'color:#f0c040;letter-spacing:0.06em;margin:0.8rem 0 0.4rem 0;">{fmt}</span>',
            unsafe_allow_html=True
        )
        render_stat_grid(stats, fields)

def render_bowling(data):
    parsed = parse_stats_table(data)
    if not parsed:
        st.info("No bowling stats available.")
        return
    fields = [
        ("Mat",   "Matches"), ("Inns",  "Innings"), ("Balls", "Balls"),
        ("Runs",  "Runs"),    ("Wkts",  "Wickets"), ("BBI",   "BBI"),
        ("BBM",   "BBM"),     ("Avg",   "Avg"),      ("Econ",  "Eco"),
        ("SR",    "SR"),      ("4W",    "4w"),        ("5W",    "5w"),
        ("10W",   "10w"),
    ]
    for fmt, stats in parsed.items():
        st.markdown(
            f'<span style="display:inline-block;background:#21262d;border:1px solid #30363d;'
            f'border-radius:6px;padding:2px 12px;font-size:0.78rem;font-weight:700;'
            f'color:#f0c040;letter-spacing:0.06em;margin:0.8rem 0 0.4rem 0;">{fmt}</span>',
            unsafe_allow_html=True
        )
        render_stat_grid(stats, fields)


# ─────────────────────────────────────────────
# SESSION STATE
# ─────────────────────────────────────────────
if "players" not in st.session_state:
    st.session_state.players = []
if "selected" not in st.session_state:
    st.session_state.selected = None


# ─────────────────────────────────────────────
# LAYOUT
# ─────────────────────────────────────────────
st.markdown("""
<div style="text-align:center;padding:2rem 0 1rem 0;">
  <span style="font-family:'Bebas Neue',sans-serif;font-size:3.5rem;
  letter-spacing:0.12em;color:#f0c040;">🏏 CRICSTATS</span><br>
  <span style="color:#8b949e;font-size:0.9rem;">
  Search any cricket player · Batting & Bowling stats across all formats</span>
</div>
""", unsafe_allow_html=True)

st.divider()

# Search bar
c1, c2 = st.columns([4, 1])
with c1:
    query = st.text_input("Player Search", placeholder="e.g. Virat Kohli, Rohit Sharma, Bumrah…", label_visibility="collapsed")
with c2:
    search_clicked = st.button("Search 🔍")

if search_clicked and query.strip():
    with st.spinner("Searching..."):
        try:
            st.session_state.players = search_players(query.strip())
            st.session_state.selected = None
        except Exception as e:
            st.error(f"Search failed: {e}")

# Results + Stats
if st.session_state.players:
    left, right = st.columns([1, 2], gap="large")

    with left:
        st.markdown(f"#### Results ({len(st.session_state.players)})")
        for p in st.session_state.players:
            is_sel = st.session_state.selected and st.session_state.selected["id"] == p["id"]
            border_col = "#f0c040" if is_sel else "#30363d"
            st.markdown(
                f'<div style="background:#161b22;border:1px solid {border_col};border-radius:10px;'
                f'padding:0.8rem 1rem;margin-bottom:0.4rem;">'
                f'<div style="font-weight:600;color:#e6edf3;">{p["name"]}</div>'
                f'<div style="font-size:0.82rem;color:#8b949e;">🏳️ {p["teamName"]}</div>'
                f'<div style="font-size:0.72rem;color:#3d444d;">ID: {p["id"]}</div></div>',
                unsafe_allow_html=True
            )
            if st.button("Select", key=f"sel_{p['id']}"):
                st.session_state.selected = p
                st.rerun()

    with right:
        if st.session_state.selected:
            sel = st.session_state.selected
            st.markdown(
                f'<div style="background:linear-gradient(135deg,#161b22,#1c2330);'
                f'border-left:4px solid #f0c040;border-radius:10px;padding:1rem 1.4rem;margin-bottom:1rem;">'
                f'<div style="font-size:1.3rem;font-weight:700;color:#e6edf3;">🏏 {sel["name"]}</div>'
                f'<div style="font-size:0.88rem;color:#8b949e;">{sel["teamName"]}</div>'
                f'<div style="font-size:0.75rem;color:#3d444d;">Player ID: {sel["id"]}</div></div>',
                unsafe_allow_html=True
            )

            tab_bat, tab_bowl = st.tabs(["🏏  Batting", "🎯  Bowling"])

            with tab_bat:
                with st.spinner("Loading batting stats..."):
                    try:
                        render_batting(get_batting(sel["id"]))
                    except Exception as e:
                        st.error(f"Could not load batting stats: {e}")

            with tab_bowl:
                with st.spinner("Loading bowling stats..."):
                    try:
                        render_bowling(get_bowling(sel["id"]))
                    except Exception as e:
                        st.error(f"Could not load bowling stats: {e}")
        else:
            st.markdown(
                '<div style="color:#8b949e;text-align:center;padding:4rem 0;">← Select a player to view stats</div>',
                unsafe_allow_html=True
            )

elif not search_clicked:
    st.markdown(
        '<div style="text-align:center;padding:3rem 0;color:#3d444d;">Search for a player above to get started</div>',
        unsafe_allow_html=True
    )