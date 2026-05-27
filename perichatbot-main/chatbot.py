import os
import requests
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("Missing GROQ_API_KEY. Check your .env file.")


def chat_with_groq(message):
    url = "https://api.groq.com/openai/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "llama-3.3-70b-versatile",
        "messages": [
            {
                "role": "system",
                "content": "You are a helpful chatbot."
            },
            {
                "role": "user",
                "content": message
            }
        ],
        "temperature": 0.7,
        "max_tokens": 1024
    }

    try:
        response = requests.post(
            url,
            json=payload,
            headers=headers
        )

        response.raise_for_status()

        data = response.json()

        return data["choices"][0]["message"]["content"]

    except requests.exceptions.HTTPError:
        print("[HTTP Error]")
        print("Status Code:", response.status_code)
        print("Response Text:", response.text)

        return "The chatbot service returned an HTTP error."

    except requests.exceptions.RequestException as e:
        print("[Request Error]")
        print(e)

        return "Unable to connect to chatbot service."

    except Exception:
        print("[Unexpected Error]")

        import traceback
        traceback.print_exc()

        return "An unexpected error occurred."