import json
from pathlib import Path
from app.sources import discover
from app.scoring import score_job
from app.storage import init_db, save_job, get_jobs
from app.report import write_report

def main():
    profile = json.loads(Path("config/profile.json").read_text(encoding="utf-8"))
    boards = json.loads(Path("config/boards.json").read_text(encoding="utf-8"))
    init_db()
    jobs = discover(boards)
    print(f"Discovered {len(jobs)} vacancies")
    for job in jobs:
        if not job.get("url") or "linkedin.com" in job["url"].lower():
            continue
        scored = score_job(job, profile)
        save_job(job, scored)
    ranked = get_jobs(profile.get("min_score", 4))
    write_report(ranked)
    print(f"Report written. {len(ranked)} jobs meet the minimum score.")

if __name__ == "__main__":
    main()
