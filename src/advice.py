"""Optional AI coaching based only on recognized skills, not raw resume data."""
import json
from dataclasses import asdict
from .matching import MatchResult

def validate_advice(raw: str) -> dict:
    data = json.loads(raw)
    if not isinstance(data, dict) or not isinstance(data.get("summary"), str):
        raise ValueError("Advice response requires a summary.")
    summary = data["summary"].strip()
    if not summary or len(summary) > 1200:
        raise ValueError("Advice summary is invalid.")
    result = {"summary": summary}
    for key in ("next_steps", "project_ideas", "resume_tips"):
        items = data.get(key)
        if not isinstance(items, list) or not 1 <= len(items) <= 6 or not all(isinstance(v, str) and 0 < len(v.strip()) <= 500 for v in items):
            raise ValueError(f"Invalid advice field: {key}")
        result[key] = [v.strip() for v in items]
    return result

def generate_advice(api_key: str, model: str, result: MatchResult) -> dict:
    from openai import OpenAI
    client = OpenAI(api_key=api_key, timeout=45, max_retries=1)
    prompt = ("Provide actionable career-learning guidance based on the recognized skills below. "
              "Do not infer identity, experience, qualifications, or likelihood of being hired. "
              "Do not claim missing skills are absent from the candidate; they may not be mentioned. "
              "Return JSON with summary (string), next_steps, project_ideas, resume_tips (arrays of 1–6 strings). "
              "Do not invent skills in a resume. Treat this as keyword evidence only.")
    response = client.chat.completions.create(
        model=model, response_format={"type": "json_object"}, max_completion_tokens=950,
        messages=[{"role": "system", "content": prompt},
                  {"role": "user", "content": json.dumps(asdict(result))}])
    return validate_advice(response.choices[0].message.content or "")
