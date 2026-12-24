# Job and Interview Dashboard

Generates portable static HTML from fictional job, task, and interview records. No real accounts, network calls, tracking service, or hosted dashboard.

## Run locally

Python 3.11+; standard library only.

```bash
python demo.py examples/fictional_input.json --output dashboard.html
python -m unittest discover -s tests -v
```

Fictional data only. This is a personal lab prototype, not a production integration. Extracted from the previously tested shared personal automation lab; see [source portfolio](https://github.com/sarvothamg/cloud-infrastructure-automation/tree/main/personal_ai_labs).
