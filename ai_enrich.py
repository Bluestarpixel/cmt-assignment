import sqlite3
import json
import yaml
from datetime import datetime
import requests

DB_NAME = "volunteer_data.db"

# ⚠️ Replace with your API key if available
API_KEY = "YOUR_API_KEY_HERE"
API_URL = "https://api.openai.com/v1/chat/completions"

def load_prompt():
    with open("prompts.yaml", "r") as f:
        return yaml.safe_load(f)["extract_prompt"]

def get_members_without_persona():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""
        SELECT id, bio FROM members
        WHERE id NOT IN (SELECT member_id FROM persona)
    """)

    rows = cur.fetchall()
    conn.close()
    return rows

def call_llm(prompt):
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "gpt-3.5-turbo",
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.2
    }

    response = requests.post(API_URL, headers=headers, json=payload)
    response.raise_for_status()
    content = response.json()["choices"][0]["message"]["content"]
    return json.loads(content)

def enrich_members():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    base_prompt = load_prompt()
    members = get_members_without_persona()

    for member_id, bio in members:
        try:
            full_prompt = base_prompt + "\n" + bio
            result = call_llm(full_prompt)

            persona = result["persona"]
            confidence = float(result["confidence"])
            skills = result["skills"]

            # insert persona
            cur.execute("""
                INSERT INTO persona (member_id, persona_label, confidence, enriched_at)
                VALUES (?, ?, ?, ?)
            """, (member_id, persona, confidence, datetime.now()))

            # insert skills
            for skill in skills:
                cur.execute("""
                    INSERT OR IGNORE INTO skills (skill_name)
                    VALUES (?)
                """, (skill,))

                cur.execute("""
                    INSERT INTO member_skills (member_id, skill_id)
                    SELECT ?, id FROM skills WHERE skill_name = ?
                """, (member_id, skill))

        except Exception as e:
            print(f"AI enrichment failed for member {member_id}: {e}")

    conn.commit()
    conn.close()
    print("AI enrichment complete")

if __name__ == "__main__":
    enrich_members()
