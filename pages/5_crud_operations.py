import streamlit as st
import pandas as pd
from sqlalchemy import create_engine, text

# ── DB Connection ──────────────────────────────────────────────
# Replace with your actual credentials
engine = create_engine("mysql+pymysql://root:admin123@localhost:3306/project_dev")

# ── CRUD Table Configuration ───────────────────────────────────
CRUD_TABLES = {
    "🏏 Players (Indian)": {
        "table":       "crud_players",
        "primary_key": "name",
        "columns":     ["name", "role", "bat_style", "bowl_style"]
    },
    "🏆 Top Batsmen": {
        "table":       "crud_top_batsmen",
        "primary_key": "player",
        "columns":     ["player", "matches", "runs", "avg", "centuries"]
    },
    "🏟️ Large Venues": {
        "table":       "crud_large_venues",
        "primary_key": "venue_name",
        "columns":     ["venue_name", "city", "country", "capacity"]
    },
    "🥇 Team Wins": {
        "table":       "crud_team_wins",
        "primary_key": "team_name",
        "columns":     ["team_name", "total_wins"]
    },
    "👤 Player Role Count": {
        "table":       "crud_player_role_count",
        "primary_key": "role",
        "columns":     ["role", "player_count"]
    },
    "📊 Format Highest Scores": {
        "table":       "crud_format_highest_scores",
        "primary_key": "format",
        "columns":     ["format", "highest_score"]
    },
}

# ── DB Helper Functions ────────────────────────────────────────
def read_table(table):
    with engine.connect() as conn:
        return pd.read_sql(f"SELECT * FROM project_dev.{table}", conn)

def insert_row(table, data: dict):
    cols = ", ".join(data.keys())
    vals = ", ".join([f":{k}" for k in data.keys()])
    with engine.begin() as conn:
        conn.execute(
            text(f"INSERT INTO project_dev.{table} ({cols}) VALUES ({vals})"),
            data
        )

def update_row(table, pk_col, pk_val, data: dict):
    sets = ", ".join([f"{k} = :{k}" for k in data.keys()])
    data[pk_col] = pk_val
    with engine.begin() as conn:
        conn.execute(
            text(f"UPDATE project_dev.{table} SET {sets} WHERE {pk_col} = :{pk_col}"),
            data
        )

def delete_row(table, pk_col, pk_val):
    with engine.begin() as conn:
        conn.execute(
            text(f"DELETE FROM project_dev.{table} WHERE {pk_col} = :val"),
            {"val": pk_val}
        )

def reset_table(crud_table, original_table):
    with engine.begin() as conn:
        conn.execute(text(f"DELETE FROM project_dev.{crud_table}"))
        conn.execute(text(f"INSERT INTO project_dev.{crud_table} SELECT * FROM project_dev.{original_table}"))

ORIGINAL_TABLES = {
    "crud_players":               "final_indian_players_df",
    "crud_top_batsmen":           "`top_batsmen.head(10)`",
    "crud_large_venues":          "large_venues",
    "crud_team_wins":             "team_wins",
    "crud_player_role_count":     "player_role_count",
    "crud_format_highest_scores": "format_highest_scores",
}

# ── Page UI ────────────────────────────────────────────────────
st.set_page_config(page_title="CRUD Operations", page_icon="🛠️", layout="wide")
st.title("🛠️ CRUD Operations")
st.caption("✅ All changes apply to duplicate tables only — original data is never modified.")

# Table selector
selected = st.selectbox("Select Table to Manage", list(CRUD_TABLES.keys()))
config   = CRUD_TABLES[selected]
table    = config["table"]
pk_col   = config["primary_key"]
cols     = config["columns"]

st.divider()

# Tabs
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📋 View", "➕ Insert", "✏️ Update", "🗑️ Delete", "🔄 Reset"
])

# ── VIEW ───────────────────────────────────────────────────────
with tab1:
    st.subheader(f"📋 All rows in `{table}`")
    try:
        df = read_table(table)
        st.dataframe(df, use_container_width=True)
        st.caption(f"Total rows: {len(df)}")
    except Exception as e:
        st.error(f"❌ Error loading table: {e}")

# ── INSERT ─────────────────────────────────────────────────────
with tab2:
    st.subheader("➕ Insert New Row")
    new_data = {}
    for col in cols:
        new_data[col] = st.text_input(f"{col}", key=f"ins_{col}")

    if st.button("➕ Insert Row", type="primary"):
        if all(v.strip() for v in new_data.values()):
            try:
                insert_row(table, new_data)
                st.success("✅ Row inserted successfully!")
                st.rerun()
            except Exception as e:
                st.error(f"❌ Insert failed: {e}")
        else:
            st.warning("⚠️ Please fill in all fields before inserting.")

# ── UPDATE ─────────────────────────────────────────────────────
with tab3:
    st.subheader("✏️ Update Existing Row")
    try:
        df = read_table(table)
        pk_values = df[pk_col].astype(str).unique().tolist()
        selected_pk = st.selectbox(f"Select {pk_col} to update", pk_values, key="upd_pk")

        if selected_pk:
            current = df[df[pk_col].astype(str) == selected_pk].iloc[0]
            update_data = {}
            for col in cols:
                if col == pk_col:
                    continue
                update_data[col] = st.text_input(
                    f"{col}",
                    value=str(current[col]),
                    key=f"upd_{col}"
                )
            if st.button("✏️ Save Update", type="primary"):
                try:
                    update_row(table, pk_col, selected_pk, update_data)
                    st.success("✅ Row updated successfully!")
                    st.rerun()
                except Exception as e:
                    st.error(f"❌ Update failed: {e}")
    except Exception as e:
        st.error(f"❌ Error: {e}")

# ── DELETE ─────────────────────────────────────────────────────
with tab4:
    st.subheader("🗑️ Delete a Row")
    try:
        df = read_table(table)
        pk_values = df[pk_col].astype(str).unique().tolist()
        selected_pk = st.selectbox(f"Select {pk_col} to delete", pk_values, key="del_pk")

        if selected_pk:
            st.dataframe(
                df[df[pk_col].astype(str) == selected_pk],
                use_container_width=True
            )
            st.warning(f"⚠️ This will permanently delete the row where **{pk_col} = '{selected_pk}'** from the duplicate table.")
            confirm = st.checkbox("✅ I confirm I want to delete this row")
            if st.button("🗑️ Delete Row", type="primary") and confirm:
                try:
                    delete_row(table, pk_col, selected_pk)
                    st.success("✅ Row deleted successfully!")
                    st.rerun()
                except Exception as e:
                    st.error(f"❌ Delete failed: {e}")
    except Exception as e:
        st.error(f"❌ Error: {e}")

# ── RESET ──────────────────────────────────────────────────────
with tab5:
    st.subheader("🔄 Reset Table to Original")
    st.info("This will wipe all changes and restore the duplicate table from the original source table.")
    st.warning(f"⚠️ All edits to `{table}` will be lost.")
    confirm_reset = st.checkbox("✅ I confirm I want to reset this table")
    if st.button("🔄 Reset Now", type="primary") and confirm_reset:
        try:
            original = ORIGINAL_TABLES[table]
            reset_table(table, original)
            st.success(f"✅ `{table}` has been reset from original data!")
            st.rerun()
        except Exception as e:
            st.error(f"❌ Reset failed: {e}")
