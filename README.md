# AI Resume Analyzer & Job Matcher

A Python and Streamlit prototype that generates career guidance from pasted resume content using an OpenAI language model.

## Features

- Password-style API-key input
- Resume-text entry
- AI-generated job-role, skill-development and potential-employer suggestions
- Results displayed in a Streamlit interface

## Tech stack

Python · Streamlit · OpenAI Python SDK

## Demo

![Resume analyzer interface](demo.png)

## Run locally

Requires Python, pip and an OpenAI API key with access to the configured model.

```bash
git clone https://github.com/yogesh-84/-resume-analyzer-ai-.git
cd -- -resume-analyzer-ai-
python -m venv .venv
# Activate the virtual environment for your shell.
pip install -r requirements.txt
streamlit run app.py
```

Enter your API key, paste sample resume text and select **Analyze Resume & Suggest Jobs**. API usage may incur costs; model availability and dependency versions may require updates.

## Project structure

| File | Purpose |
| --- | --- |
| `app.py` | Streamlit interface and model request |
| `requirements.txt` | Python dependencies |
| `demo.png` | Interface screenshot |

## Limitations and privacy

This is a prototype for career exploration, not an automated hiring or screening system. It does not validate job openings. AI suggestions can be inaccurate or biased; review them independently. Resume text is sent to an external model provider, so use synthetic or de-identified examples. Never commit API credentials.

## Attribution

The application source credits **Sahil Shaikh**. This repository retains that attribution.
