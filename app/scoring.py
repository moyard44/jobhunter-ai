import re

def score_job(job, profile):
    title = (job.get("title") or "").lower()
    desc = (job.get("description") or "").lower()
    location = (job.get("location") or "").lower()
    text = f"{title}\n{desc}"
    positives = [k for k in profile.get("positive_keywords", []) if k.lower() in text]
    negatives = [k for k in profile.get("negative_keywords", []) if k.lower() in text]
    score = min(10, len(positives) * 1.25)
    if any(t.lower() in title for t in profile.get("target_titles", [])):
        score += 2
    if any(x in location for x in ["remote", "tunisia", "emea", "worldwide"]):
        score += 1
    if negatives:
        score -= min(8, len(negatives) * 2)
    if job.get("posted_at"):
        score += 0.25
    return {
        "score": round(max(0, min(10, score)), 1),
        "matched_keywords": positives[:12],
        "warnings": negatives[:8],
        "competition_signal": competition_signal(job)
    }

def competition_signal(job):
    # Signals only; never pretend this is an applicant count.
    title = (job.get("title") or "").lower()
    company = (job.get("company") or "").lower()
    description = (job.get("description") or "").lower()
    signals = []
    if any(x in title for x in ["graduate", "intern", "trainee"]):
        signals.append("Entry-level/graduate wording may attract many applicants")
    if any(x in description for x in ["hundreds of applicants", "high volume"]):
        signals.append("Employer mentions high application volume")
    if any(x in company for x in ["google", "amazon", "microsoft", "meta", "apple"]):
        signals.append("Very well-known employer; potentially more competition")
    if not signals:
        signals.append("No reliable public competition signal found")
    return signals
