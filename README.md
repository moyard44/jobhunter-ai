# JobHunter AI — free cloud starter

This first milestone discovers and ranks jobs from configured Greenhouse, Lever and Ashby company boards.
It does **not** submit applications yet. That comes after discovery is reliable.

## 1. Create a private GitHub repository

Create a new **private** repository named `jobhunter-ai`, then upload the contents of this folder.

Keep your CV, passwords, email tokens and application data out of Git. Do not make this repository public.

## 2. Configure company career boards

Edit `config/boards.json`. Add company board identifiers:
- Greenhouse: the board token in `boards.greenhouse.io/<token>`
- Lever: the site name in `jobs.lever.co/<site>`
- Ashby: the job board name in `jobs.ashbyhq.com/<name>`

Start with 20–40 small/mid-sized employers, research firms, SaaS companies and remote-first firms.
This starter cannot magically enumerate every company on the internet; the board list is the discovery seed.

## 3. Configure your profile

Edit `config/profile.json` with your accurate CV facts, preferred job titles, locations and exclusions.
Do not add skills or experience you cannot substantiate.

## 4. Run locally (optional)

Requires Python 3.11+:

```bash
pip install -r requirements.txt
python -m app.main
```

Results are saved to `reports/latest.md` and `data/jobs.sqlite`.

## 5. Enable daily cloud runs

Push the project to your private GitHub repository. GitHub Actions is configured to run daily at 08:17 UTC (09:17 Tunisia time in winter; adjust if needed) and can also be started manually from Actions.

On GitHub:
1. Open the repository's **Actions** tab.
2. Enable workflows if prompted.
3. Choose **Daily job discovery** → **Run workflow**.

GitHub Free currently includes 2,000 Actions minutes/month for private repositories. Scheduled jobs can be delayed during high-load periods, so this is not a guaranteed exact-time scheduler.

## What this version does

- Reads public vacancies from configured Greenhouse, Lever and Ashby boards.
- Deduplicates jobs in SQLite.
- Filters obvious mismatches (native German, senior roles, incompatible location).
- Scores role relevance and available low-competition signals.
- Writes a ranked Markdown report.

## Important limitations

- No source can reliably reveal the true number of applicants for every vacancy. Competition is estimated from public signals, never represented as an actual applicant count.
- Public ATS endpoints and websites can change or impose restrictions.
- This version does not apply, bypass CAPTCHAs, or evade website access controls.
- Later application automation must respect each site's terms, avoid duplicate submissions, and stop for verification or questions it cannot answer truthfully.
- A €0 cloud setup has limited compute and no guaranteed unlimited AI inference. The initial ranking is rule-based and free.

## Next milestone

After the first report is working, add:
1. CV ingestion and verified candidate profile.
2. AI-tailored CV and cover-letter generation using a chosen free/quota-limited model or a local model during development.
3. Application adapters for supported ATS forms.
4. Email confirmation monitoring and a submission audit log.
