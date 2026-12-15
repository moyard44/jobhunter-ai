import requests
from datetime import datetime, timezone

HEADERS = {"User-Agent": "JobHunterAI/0.1 (personal job discovery; respectful public ATS access)"}
TIMEOUT = 20

def get_json(url):
    r = requests.get(url, headers=HEADERS, timeout=TIMEOUT)
    r.raise_for_status()
    return r.json()

def greenhouse(boards):
    out = []
    for b in boards:
        token = b.get("token", "")
        if not token or token.startswith("REPLACE_"):
            continue
        try:
            data = get_json(f"https://boards-api.greenhouse.io/v1/boards/{token}/jobs?content=true")
            for x in data.get("jobs", []):
                out.append({
                    "source": "Greenhouse", "company": b["company"],
                    "title": x.get("title", ""), "location": (x.get("location") or {}).get("name", ""),
                    "url": x.get("absolute_url", ""),
                    "description": x.get("content", ""),
                    "posted_at": x.get("updated_at", "")
                })
        except Exception as e:
            print(f"[WARN] Greenhouse {b.get('company')}: {e}")
    return out

def lever(boards):
    out = []
    for b in boards:
        site = b.get("site", "")
        if not site or site.startswith("REPLACE_"):
            continue
        try:
            data = get_json(f"https://api.lever.co/v0/postings/{site}?mode=json")
            for x in data:
                categories = x.get("categories") or {}
                out.append({
                    "source": "Lever", "company": b["company"],
                    "title": x.get("text", ""), "location": categories.get("location", ""),
                    "url": x.get("hostedUrl", ""),
                    "description": (x.get("descriptionPlain") or "") + "\n" + (x.get("additionalPlain") or ""),
                    "posted_at": ""
                })
        except Exception as e:
            print(f"[WARN] Lever {b.get('company')}: {e}")
    return out

def ashby(boards):
    out = []
    for b in boards:
        board = b.get("board", "")
        if not board or board.startswith("REPLACE_"):
            continue
        try:
            data = get_json(f"https://api.ashbyhq.com/posting-api/job-board/{board}")
            for x in data.get("jobs", []):
                out.append({
                    "source": "Ashby", "company": b["company"],
                    "title": x.get("title", ""), "location": x.get("location", ""),
                    "url": x.get("jobUrl", ""),
                    "description": x.get("descriptionPlain", "") or x.get("descriptionHtml", ""),
                    "posted_at": x.get("publishedAt", "")
                })
        except Exception as e:
            print(f"[WARN] Ashby {b.get('company')}: {e}")
    return out

def discover(config):
    return (
        greenhouse(config.get("greenhouse", []))
        + lever(config.get("lever", []))
        + ashby(config.get("ashby", []))
    )
