# Volunteer Mentor Discovery System

**Shadow Source of Truth Prototype**

---

## Overview

This project is a prototype implementation of a **Shadow Source of Truth** for the CMT Association’s Volunteer-First Operating System.

The goal is to transform noisy, human-generated volunteer data into a clean, structured, AI-enriched database that enables intelligent querying and ranking of volunteers (for example, identifying potential mentors).

This system demonstrates an end-to-end data pipeline:

- ingestion and normalization of raw data  
- AI-assisted enrichment  
- persistence in a normalized relational database  
- a query and ranking interface for decision-making  

---

## System Architecture

Raw CSV
↓
ETL Layer (etl.py)
↓
Normalized SQLite Database (volunteer_data.db)
↓
AI Enrichment Layer (ai_enrich.py)
↓
Query & Ranking Interface (Streamlit app.py)


---

## Components

### 1. ETL Layer — Ingest & Normalize (`etl.py`)

- Loads raw CSV data  
- Normalizes member names and dates  
- Handles missing or malformed records gracefully  
- Logs invalid rows without stopping the pipeline  

**Design decision:**  
The ETL layer is built to adapt to real-world, inconsistent schemas rather than assuming ideal input.

---

### 2. Persistence & Data Modeling (`db.py`)

Data is stored in a normalized SQLite database, designed for scalability and query efficiency.

**Key tables:**

- `members` — core volunteer information  
- `skills` — deduplicated skill vocabulary  
- `member_skills` — many-to-many relationship between members and skills  
- `persona` — AI-derived persona labels and confidence scores  
- `metadata` — ingestion and processing timestamps  

---

### 3. AI Enrichment Layer (`ai_enrich.py`)

Each volunteer bio is analyzed to extract:

- Skills (structured and queryable)  
- Persona classification:
  - Mentor Material  
  - Needs Guidance  
  - Passive  
- Confidence score (0–1)

**LLM Design**

- Prompts are config-driven (`prompts.yaml`)  
- Enrichment is idempotent (no duplicate AI outputs)  
- Low-confidence outputs are explicitly supported  

**Graceful Fallback**

For local testing and reproducibility, a rule-based fallback enrichment is implemented when an external LLM API is unavailable.  
This ensures the pipeline remains functional while preserving a production-ready architecture for real LLM integration.

---

### 4. Query & Ranking Interface (`app.py`)

A minimal Streamlit UI enables:

- filtering volunteers by persona  
- filtering by minimum confidence threshold  
- ranking results by confidence score  
- viewing aggregated skills per volunteer  

**Example use case:**  
“Show potential mentors ranked by confidence score.”

---

## How to Run (Windows)

### 1. Create virtual environment
        
        powershell
python -m venv venv
venv\Scripts\activate
2. Install dependencies
pip install -r requirements.txt

3. Run ETL
python etl.py

4. Create & populate database
python db.py

5. Run AI enrichment
python ai_enrich.py

6. Launch the UI
python -m streamlit run app.py


Open in browser:
http://localhost:8501

Configuration & Security

API keys are never hard-coded

Credentials are injected using environment variables

Example:

setx GEMINI_API_KEY "your_api_key_here"


No secrets are committed to version control.

Assumptions & Limitations

The dataset is assumed to be representative of volunteer data

AI enrichment quality depends on the quality of bios

Rule-based enrichment is used as a fallback when LLM APIs are unavailable

SQLite is used for simplicity; the schema is compatible with larger RDBMS systems

Engineering Judgment Highlights

Clear separation of concerns across ETL, enrichment, persistence, and UI

Config-driven AI prompts

Idempotent enrichment logic

Graceful degradation when external services fail

Emphasis on maintainability and explainability

Conclusion

This project demonstrates how a Shadow Source of Truth can be constructed from messy real-world data using thoughtful engineering practices and AI-assisted enrichment.
It aligns closely with the goals of the CMT Association’s Volunteer-First Operating System and is designed to be extensible and production-ready in concept.

Author,

Sameer Patil.