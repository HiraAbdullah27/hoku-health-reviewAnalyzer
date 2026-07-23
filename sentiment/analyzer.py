import json
import sys
import os
from openai import OpenAI

sys.path.append(os.path.join(os.path.dirname(__file__), "..", "shared"))
from config import GROQ_API_KEY, GROQ_BASE_URL, GROQ_MODEL
from prompt import SENTIMENT_PROMPT

client = OpenAI(api_key=GROQ_API_KEY, base_url=GROQ_BASE_URL)


def clean_json_response(text: str) -> str:
    text = text.strip()
    if text.startswith("```"):
        text = text.split("```")[1]
        if text.startswith("json"):
            text = text[4:]
    return text.strip()


def analyze_sentiment(review_text: str) -> dict:
    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[
            {"role": "system", "content": "You are a healthcare review sentiment analyzer. Always respond with valid JSON only, no extra text."},
            {"role": "user", "content": SENTIMENT_PROMPT.format(review_text=review_text)}
        ],
        temperature=0.3
    )
    raw_text = response.choices[0].message.content
    cleaned = clean_json_response(raw_text)
    return json.loads(cleaned)