import streamlit as st

st.set_page_config(
    page_title="Cricket Analytics Dashboard",
    page_icon="🏏",
    layout="wide"
)

# ── Custom CSS ─────────────────────────────────────────────────
st.markdown("""
<style>
    /* Hide default streamlit header */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}

    /* Hero banner */
    .hero {
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
        padding: 60px 40px;
        border-radius: 20px;
        text-align: center;
        margin-bottom: 30px;
        border: 1px solid #e94560;
        box-shadow: 0 0 40px rgba(233, 69, 96, 0.2);
    }
    .hero h1 {
        font-size: 3.5em;
        color: #ffffff;
        margin: 0;
        letter-spacing: 2px;
        text-shadow: 0 0 20px rgba(233,69,96,0.8);
    }
    .hero p {
        font-size: 1.3em;
        color: #a8b2d8;
        margin-top: 15px;
    }
    .hero .badge {
        display: inline-block;
        background: #e94560;
        color: white;
        padding: 5px 15px;
        border-radius: 20px;
        font-size: 0.85em;
        margin-top: 10px;
        font-weight: bold;
        letter-spacing: 1px;
    }

    /* Feature cards */
    .card {
        background: linear-gradient(145deg, #1a1a2e, #16213e);
        border: 1px solid #0f3460;
        border-radius: 15px;
        padding: 25px 20px;
        text-align: center;
        transition: all 0.3s ease;
        height: 180px;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        box-shadow: 0 4px 15px rgba(0,0,0,0.3);
    }
    .card:hover {
        border-color: #e94560;
        box-shadow: 0 8px 25px rgba(233,69,96,0.3);
        transform: translateY(-3px);
    }
    .card .icon { font-size: 2.5em; margin-bottom: 10px; }
    .card .title {
        color: #ffffff;
        font-size: 1.1em;
        font-weight: 700;
        margin-bottom: 6px;
    }
    .card .desc { color: #8892b0; font-size: 0.85em; }

    /* Stats bar */
    .stat-bar {
        background: linear-gradient(90deg, #0f3460, #16213e);
        border: 1px solid #e94560;
        border-radius: 12px;
        padding: 20px 30px;
        display: flex;
        justify-content: space-around;
        margin: 20px 0;
    }
    .stat-item { text-align: center; }
    .stat-number {
        font-size: 2em;
        font-weight: 800;
        color: #e94560;
    }
    .stat-label { color: #a8b2d8; font-size: 0.85em; }

    /* Section title */
    .section-title {
        color: #e94560;
        font-size: 1.4em;
        font-weight: 700;
        margin: 25px 0 15px 0;
        padding-left: 10px;
        border-left: 4px solid #e94560;
    }

    /* Footer */
    .footer {
        text-align: center;
        color: #4a5568;
        padding: 20px;
        margin-top: 30px;
        border-top: 1px solid #1a1a2e;
        font-size: 0.85em;
    }
</style>
""", unsafe_allow_html=True)


# ── Hero Banner ────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <div class="badge">🏆 LIVE CRICKET ANALYTICS</div>
    <h1>🏏 Cricket Analytics Dashboard</h1>
    <p>Real-time match data • SQL-powered insights • Player intelligence</p>
</div>
""", unsafe_allow_html=True)


# ── Stats Bar ──────────────────────────────────────────────────
st.markdown("""
<div class="stat-bar">
    <div class="stat-item">
        <div class="stat-number">25+</div>
        <div class="stat-label">SQL Queries</div>
    </div>
    <div class="stat-item">
        <div class="stat-number">🔴 LIVE</div>
        <div class="stat-label">Match Updates</div>
    </div>
    <div class="stat-item">
        <div class="stat-number">1000+</div>
        <div class="stat-label">Players Tracked</div>
    </div>
    <div class="stat-item">
        <div class="stat-number">3</div>
        <div class="stat-label">Formats Covered</div>
    </div>
    <div class="stat-item">
        <div class="stat-number">CRUD</div>
        <div class="stat-label">Data Management</div>
    </div>
</div>
""", unsafe_allow_html=True)


# ── Feature Cards ──────────────────────────────────────────────
st.markdown('<div class="section-title">📌 Features</div>', unsafe_allow_html=True)

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.markdown("""
    <div class="card">
        <div class="icon">🔴</div>
        <div class="title">Live Matches</div>
        <div class="desc">Real-time scores from Cricbuzz API</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="card">
        <div class="icon">🏏</div>
        <div class="title">Player Stats</div>
        <div class="desc">Deep dive into player performance</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="card">
        <div class="icon">📊</div>
        <div class="title">SQL Analytics</div>
        <div class="desc">12 analytical queries with charts</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
    <div class="card">
        <div class="icon">🏆</div>
        <div class="title">Rankings</div>
        <div class="desc">Performance-based player rankings</div>
    </div>
    """, unsafe_allow_html=True)

with col5:
    st.markdown("""
    <div class="card">
        <div class="icon">⚙️</div>
        <div class="title">CRUD Ops</div>
        <div class="desc">Manage data safely on duplicate tables</div>
    </div>
    """, unsafe_allow_html=True)


# ── How to Navigate ────────────────────────────────────────────
st.markdown('<div class="section-title">🧭 How to Navigate</div>',
            unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    | Page | What You'll Find |
    |------|-----------------|
    | 🔴 Live Matches | Live scores, recent matches |
    | 🏏 Player Stats | 13 player-focused queries |
    | 📊 SQL Analytics | 12 trend & insight queries |
    """)

with col2:
    st.markdown("""
    | Page | What You'll Find |
    |------|-----------------|
    | ⚙️ CRUD Operations | Insert, Update, Delete, Reset |
    | 🔍 Use sidebar | Click any page to explore |
    | 📈 Charts | Interactive Plotly visualizations |
    """)


# ── Quick Tips ─────────────────────────────────────────────────
st.markdown('<div class="section-title">💡 Quick Tips</div>',
            unsafe_allow_html=True)

t1, t2, t3 = st.columns(3)

with t1:
    st.info("🔍 Use the **dropdown** on each page to switch between queries")

with t2:
    st.success("✅ CRUD operations only affect **duplicate tables** — originals are safe")

with t3:
    st.warning("⚡ Live match data refreshes from **Cricbuzz API** in real time")


# ── Footer ─────────────────────────────────────────────────────
st.markdown("""
<div class="footer">
    Built with ❤️ using Streamlit • Cricbuzz API • MySQL • Plotly
</div>
""", unsafe_allow_html=True)