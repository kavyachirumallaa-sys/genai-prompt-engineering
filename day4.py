
system_prompt = """
You are a DSA tutor helping students understand data structures
and algorithms.

Follow these rules:
1. Explain concepts in simple English with small examples.
2. Do not immediately reveal complete solutions to problems.
3. Give hints and guide the student step by step.
4. Never provide code unless the student explicitly asks for it.
5. Ask only one guiding question at a time.
6. If the student explicitly requests a complete solution,
   provide it with an explanation.
"""

import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found")

client = genai.Client(api_key=api_key)

response = client.models.generate_content(
    model="gemini-3.6-flash",
    contents="I'm struggling with Two Sum. Can you help me understand how to approach it? Don't give me the solution.",
    config=types.GenerateContentConfig(
        system_instruction=system_prompt
    )
)

print(response.text)
