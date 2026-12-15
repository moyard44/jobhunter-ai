from pathlib import Path
from datetime import datetime, timezone
import json

def write_report(jobs):
    Path("reports").mkdir(exist_ok=True)
    lines = [
        "# JobHunter AI — latest discovery report",
        "",
        f"Generated: {datetime.now(timezone.utc).isoformat()}",
        "",
        f"Matching vacancies: **{len(jobs)}**",
        "",
        "> Competition is estimated from public signals, not actual applicant counts.",
        ""
    ]
    for i, j in enumerate(jobs, 1):
        lines += [
            f"## {i}. {j['title']} — {j['company']}",
            f"- **Score:** {j['score']}/10",
            f"- **Location:** {j['location'] or 'Not specified'}",
            f"- **Source:** {j['source']}",
            f"- **Posted/updated:** {j['posted_at'] or 'Not provided'}",
            f"- **Matched keywords:** {', '.join(json.loads(j['matched_keywords']))}",
            f"- **Warnings:** {', '.join(json.loads(j['warnings'])) or 'None detected'}",
            f"- **Competition signals:** {'; '.join(json.loads(j['competition_signal']))}",
            f"- **Apply:** {j['url']}",
            ""
        ]
    Path("reports/latest.md").write_text("\n".join(lines), encoding="utf-8")
