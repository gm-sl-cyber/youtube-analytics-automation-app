from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_ai_insights(prev: dict, curr: dict) -> dict:
    prompt = f"""
You are a YouTube growth analyst.

Compare two months and return STRICT JSON with:
- summary: 1 short paragraph
- insights: exactly 3 bullet points
- actions: exactly 3 action items

Do NOT use markdown.
Do NOT use tables.
Do NOT use special symbols.

Previous Month:
{prev}

Current Month:
{curr}
"""

    res = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3
    )

    return eval(res.choices[0].message.content)
