# Resume Skill Profile

A Streamlit prototype that compares recognized skill mentions in a resume and a target job description. Local comparison and PDF export work without an API key. Optional AI coaching uses only the resulting skill lists, with explicit consent.

## Features

- PDF or pasted resume text with bounded input validation
- Job-description comparison using a transparent, curated skill dictionary
- Matched, unmentioned and additional skill lists
- Keyword coverage with a clear explanation of its limits
- Optional structured OpenAI coaching and actionable learning ideas
- In-memory, downloadable PDF report
- Local-first privacy, unit tests and CI

## Run locally

```bash
git clone https://github.com/yogesh-84/-resume-analyzer-ai-.git
cd -- -resume-analyzer-ai-
python -m venv .venv
# Activate the environment for your shell.
pip install -r requirements.txt
streamlit run app.py
```

Paste a target job description and upload a PDF or paste a resume. Select Compare skills. For optional AI coaching, supply your own API key and consent to sending only recognized skill lists to the model provider. The configurable model may require account access and API costs.

### Docker

```bash
docker build -t resume-profile .
docker run --rm -p 127.0.0.1:8501:8501 resume-profile
```

### Tests

```bash
python -m unittest discover -s tests -v
```

## Structure

- app.py — Streamlit interface and session state
- src/extraction.py — PDF extraction and input checks
- src/matching.py — skill vocabulary and overlap
- src/advice.py — optional model client and response validation
- src/report.py — in-memory PDF export
- tests/ — deterministic comparison, validation and PDF tests

## Scope and privacy

The skill dictionary is limited; a missing keyword is not proof a skill is absent. Coverage is **not** a hiring score, applicant ranking, or job-outcome prediction. The app does not validate qualifications or job availability. Scan-only PDFs require OCR. Raw resume/job text is not intentionally stored on disk or transmitted by the optional coaching function. Use locally with authorized or synthetic documents. Don't commit personal resume information or API keys.

**Maintainer: Yogesh Kamble** ([@yogesh-84](https://github.com/yogesh-84)).

The previous application source credits **Sahil Shaikh**; original source attribution is retained. Verify reuse permissions before distributing modified code.
