import sqlite3, json
from pathlib import Path

DB = Path("data/jobs.sqlite")

def init_db():
    DB.parent.mkdir(exist_ok=True)
    with sqlite3.connect(DB) as c:
        c.execute("""CREATE TABLE IF NOT EXISTS jobs (
            url TEXT PRIMARY KEY, source TEXT, company TEXT, title TEXT,
            location TEXT, description TEXT, posted_at TEXT,
            score REAL, matched_keywords TEXT, warnings TEXT,
            competition_signal TEXT, first_seen TEXT DEFAULT CURRENT_TIMESTAMP
        )""")

def save_job(job, scored):
    with sqlite3.connect(DB) as c:
        c.execute("""INSERT OR IGNORE INTO jobs
        (url,source,company,title,location,description,posted_at,score,matched_keywords,warnings,competition_signal)
        VALUES (?,?,?,?,?,?,?,?,?,?,?)""", (
            job.get("url"), job.get("source"), job.get("company"), job.get("title"),
            job.get("location"), job.get("description"), job.get("posted_at"),
            scored["score"], json.dumps(scored["matched_keywords"]),
            json.dumps(scored["warnings"]), json.dumps(scored["competition_signal"])
        ))

def get_jobs(min_score=0):
    with sqlite3.connect(DB) as c:
        c.row_factory = sqlite3.Row
        return [dict(r) for r in c.execute(
            "SELECT * FROM jobs WHERE score >= ? ORDER BY score DESC, first_seen DESC", (min_score,)
        ).fetchall()]
