
import os
import time
from dotenv import load_dotenv
from google import genai
from google.genai import errors

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found")

client = genai.Client(api_key=api_key)

prompt = input("You: ")
max_attempts = 3

for attempt in range(max_attempts):
    received_text = False

    try:
        response = client.models.generate_content_stream(
            model="gemini-3.6-flash",
            contents=prompt
        )

        for chunk in response:
            if chunk.text:
                received_text = True
                print(chunk.text, end="", flush=True)

        print()
        break

    except errors.APIError as e:

        if received_text:
            print("\nResponse interrupted. Please try again.")
            break

        if e.code in (500, 503):

            if attempt == max_attempts - 1:
                print("Maximum attempts reached.")
                break

            delay = 2 ** (attempt + 1)

            print(f"Server error: {e.code}")
            print(f"Retrying in {delay} seconds...")

            time.sleep(delay)

        elif e.code == 429:
            print("Rate limit or quota exceeded.")
            break

        elif e.code == 404:
            print("Model not found.")
            break

        else:
            print("API error:", e)
            break

    except Exception as e:
        print("Unexpected error:", e)
        break
