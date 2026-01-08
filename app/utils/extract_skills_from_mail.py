import os
import requests
import json
from app.core.config import get_settings

settings = get_settings()

def extract_skills_from_email(email_text: str) -> list[str]:
    prompt = f"""
You are an expert HR NLP system.

Extract only technical and functional skills from the email content.
Do NOT explain anything.
Do NOT add extra text.

Rules:
- Normalize skills (e.g., "Python 3" → "Python")
- Remove duplicates
- Return valid JSON only

JSON format:
{{
  "skills": ["skill1", "skill2"]
}}

Email:
\"\"\"
{email_text}
\"\"\"
"""

    response = requests.post(
        settings.ollama_url,
        json={
            "model": settings.model,
            "prompt": prompt,
            "stream": False
        },
        timeout=60
    )

    result = response.json()["response"]

    try:
        return json.loads(result)["skills"]
    except Exception:
        return []