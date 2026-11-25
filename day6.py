
import os
import json
from google.genai import types
from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel, Field, ValidationError


class Resume(BaseModel):
    name: str
    education: str
    skills: list[str]
    experience_months: int = Field(ge=0, strict=True)


load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found")

client = genai.Client(api_key=api_key)

prompt = input("You: ")

response = client.models.generate_content(
    model="gemini-3.6-flash",
    contents=prompt,
    config=types.GenerateContentConfig(
        response_mime_type="application/json",
        response_schema=Resume
    )
)

try:
    data = json.loads(response.text)

    validated_data = Resume.model_validate(data)

    print(validated_data)

except json.JSONDecodeError:
    print("Invalid JSON response")

except ValidationError as e:
    print("Validation failed:", e)
