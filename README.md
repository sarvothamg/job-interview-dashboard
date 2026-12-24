# Job and Interview Dashboard

Python 3.11+; standard library only. Two modes: a simple original fictional lab, and a richer career snapshot renderer with deduplication, evidence-based keyword screening, a search filter, recruiter inbox, interviews, application follow-up and source status.

## Run locally

```bash
python demo.py examples/fictional_input.json --output dashboard.html
python career.py examples/career_snapshot.json --output career-dashboard.html
python -m unittest discover -s tests -v
```

Open the generated HTML in a browser. No dependency installation is required.

## Live-data workflow

The renderer accepts JSON snapshots from separately authorized job-search, mail and calendar connectors. For a private deployment, a trusted scheduled collector can supply current records and regenerate the dashboard. Do not commit personal exports, tokens, HTML containing personal data, or employer information. The checked-in example is fictional. The renderer itself performs no network I/O and does not implement direct LinkedIn, email or calendar APIs. The public portfolio contains no credentials.

A job shortlist is not a hiring probability: keyword matches are literal evidence from the supplied excerpt and skills, not a claim of fit. H-1B sponsorship/C2C must be confirmed. Applications are prepared and reviewed; the renderer never submits an application or sends messages or changes calendar events. Track Applied only after verified submission.

Original lab extracted from the [source portfolio](https://github.com/sarvothamg/cloud-infrastructure-automation/tree/main/personal_ai_labs).
