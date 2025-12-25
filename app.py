import streamlit as st
import sqlite3
from datetime import datetime

DB_NAME = "volunteer_data.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def query_members(min_confidence):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT m.name,
               p.persona_label,
               p.confidence,
               m.joined_date,
               m.bio
        FROM members m
        JOIN persona p ON m.id = p.member_id
        WHERE p.confidence >= ?
        ORDER BY p.confidence DESC, m.joined_date DESC
    """, (min_confidence,))

    rows = cur.fetchall()
    conn.close()
    return rows

st.set_page_config(page_title="Volunteer Query System", layout="wide")

st.title("Volunteer Mentor Discovery")
st.write("Query and rank volunteers from the Shadow Source of Truth")

min_conf = st.slider(
    "Minimum confidence threshold",
    min_value=0.0,
    max_value=1.0,
    value=0.5,
    step=0.05
)

if st.button("Search"):
    results = query_members(min_conf)

    if not results:
        st.warning("No matching volunteers found.")
    else:
        for name, persona, confidence, joined_date, bio in results:
            with st.container():
                st.subheader(name)
                st.write(f"**Persona:** {persona}")
                st.write(f"**Confidence:** {confidence}")
                st.write(f"**Last Active:** {joined_date}")
                st.write(f"**Bio:** {bio}")
                st.divider()
