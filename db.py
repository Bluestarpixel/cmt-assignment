import sqlite3
from datetime import datetime

DB_NAME = "volunteer_data.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def create_tables():
    conn = get_connection()
    cur = conn.cursor()

    # Members table
    cur.execute("""
        CREATE TABLE IF NOT EXISTS members (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            city TEXT,
            bio TEXT,
            joined_date DATE,
            created_at TIMESTAMP
        )
    """)

    # Skills table
    cur.execute("""
        CREATE TABLE IF NOT EXISTS skills (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            skill_name TEXT UNIQUE
        )
    """)

    # Member-Skill mapping
    cur.execute("""
        CREATE TABLE IF NOT EXISTS member_skills (
            member_id INTEGER,
            skill_id INTEGER,
            FOREIGN KEY(member_id) REFERENCES members(id),
            FOREIGN KEY(skill_id) REFERENCES skills(id)
        )
    """)

    # Persona table
    cur.execute("""
        CREATE TABLE IF NOT EXISTS persona (
            member_id INTEGER PRIMARY KEY,
            persona_label TEXT,
            confidence REAL,
            enriched_at TIMESTAMP,
            FOREIGN KEY(member_id) REFERENCES members(id)
        )
    """)

    # Metadata table
    cur.execute("""
        CREATE TABLE IF NOT EXISTS metadata (
            member_id INTEGER PRIMARY KEY,
            processed BOOLEAN,
            processed_at TIMESTAMP,
            FOREIGN KEY(member_id) REFERENCES members(id)
        )
    """)

    conn.commit()
    conn.close()

if __name__ == "__main__":
    create_tables()
    print("Database & tables created successfully")
from etl import load_and_clean_csv

def insert_members():
    conn = get_connection()
    cur = conn.cursor()

    df = load_and_clean_csv()

    for _, row in df.iterrows():
        cur.execute("""
            INSERT INTO members (name, bio, joined_date, created_at)
            VALUES (?, ?, ?, ?)
        """, (
            row["name"],
            row["bio"],
            row["last_active_date"],
            datetime.now()
        ))

    conn.commit()
    conn.close()
    print(f"Inserted {len(df)} members into database")

if __name__ == "__main__":
    create_tables()
    insert_members()
