import requests
import os
import json
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GROQ_API_KEY")

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"


def generate_questions(text: str):
    """
    Generate quiz questions from given text using Groq LLM
    """

    # limit size to avoid token overflow
    text = text[:4000]

    prompt = f"""
Generate quiz questions from the following educational content.

Return ONLY valid JSON.
Do NOT include markdown or explanations.

Question Types Required:
1. Multiple Choice (MCQ)
2. True/False
3. Fill in the blank

Return format:

[
  {{
    "question": "What is a triangle?",
    "type": "MCQ",
    "options": ["A shape with 3 sides", "A shape with 4 sides", "A circle", "A line"],
    "answer": "A shape with 3 sides",
    "difficulty": "easy"
  }},
  {{
    "question": "A triangle has three sides.",
    "type": "true_false",
    "answer": "true",
    "difficulty": "easy"
  }},
  {{
    "question": "A triangle has ____ sides.",
    "type": "fill_blank",
    "answer": "three",
    "difficulty": "easy"
  }}
]

Educational Content:
{text}
"""

    try:

        response = requests.post(
            GROQ_URL,
            headers={
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json"
            },
            json={
                "model": "llama-3.1-8b-instant",
                "messages": [
                    {"role": "user", "content": prompt}
                ],
                "temperature": 0.3
            }
        )

        result = response.json()

        # print raw response for debugging
        print("Groq Raw Response:", result)

        # check API error
        if "choices" not in result:
            raise Exception(f"GROQ API Error: {result}")

        content = result["choices"][0]["message"]["content"]

        # remove markdown if returned
        content = content.replace("```json", "").replace("```", "").strip()

        try:
            questions = json.loads(content)
        except json.JSONDecodeError:
            raise Exception(f"Invalid JSON returned by model: {content}")

        return questions

    except Exception as e:
        print("LLM Generation Error:", str(e))
        return []