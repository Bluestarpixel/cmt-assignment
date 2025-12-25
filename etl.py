import pandas as pd
from dateutil import parser
import logging

# setup logging
logging.basicConfig(
    filename="error.log",
    level=logging.ERROR,
    format="%(asctime)s - %(message)s"
)

def clean_name(name):
    try:
        return str(name).strip().title()
    except:
        return None

def clean_date(date_str):
    try:
        return parser.parse(str(date_str), fuzzy=True).date()
    except:
        return None

def load_and_clean_csv(path="data/raw.csv"):
    df = pd.read_csv(path)
    cleaned_rows = []

    for idx, row in df.iterrows():
        try:
            name = clean_name(row.get("member_name"))
            bio = row.get("bio_or_comment", "")
            last_active = clean_date(row.get("last_active_date"))

            if not name:
                raise ValueError("Missing member name")

            cleaned_rows.append({
                "name": name,
                "bio": bio,
                "last_active_date": last_active
            })

        except Exception as e:
            logging.error(f"Row {idx} skipped: {e}")

    return pd.DataFrame(cleaned_rows)

if __name__ == "__main__":
    df = load_and_clean_csv()
    print(df.head())
