from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_report(prev_data, curr_data):
    prompt = f"""
    You are a YouTube Growth Expert. Create a professional, user-friendly monthly comparison report.
    
    DATA:
    - Previous Month: {prev_data}
    - Current Month: {curr_data}

    FORMATTING RULES:
    1. Use Markdown with clear headings (##).
    2. Start with an "Executive Summary" (3 bullet points).
    3. Create a comparison table for: Views, Watch Time, and Subscribers.
    4. Add a "Win of the Month" and "Area for Improvement" section.
    5. Insights & Recommendations (bullet points)
    6. Keep the tone encouraging and actionable.
    
    Keep it concise but visually organized with bold text for key numbers.
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content
