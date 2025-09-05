from pathlib import Path
import sqlite3, csv

ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "data" / "citations.db"
SCHEMA = ROOT / "data" / "schema.sql"
TALKS = ROOT / "data" / "seed_talks.csv"
SCRIPTURES = ROOT / "data" / "seed_scriptures.csv"
CITATIONS = ROOT / "data" / "seed_citations.csv"

def run():
    if DB_PATH.exists(): DB_PATH.unlink()
    conn = sqlite3.connect(DB_PATH)
    with open(SCHEMA) as f: conn.executescript(f.read())
    def load(path, table):
        with open(path) as f:
            reader = csv.DictReader(f)
            cols = reader.fieldnames
            sql = f"INSERT INTO {table} ({','.join(cols)}) VALUES ({','.join(['?']*len(cols))})"
            for row in reader: conn.execute(sql, [row[c] for c in cols])
        conn.commit()
    load(TALKS, "talks"); load(SCRIPTURES, "scriptures"); load(CITATIONS, "citations")
    print("DB initialized", DB_PATH)

if __name__ == "__main__": run()
