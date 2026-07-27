import os
import requests
from dotenv import load_dotenv

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
MODEL_NAME = os.getenv("MODEL_NAME")

BASE_API_URL = "https://openrouter.ai/api/v1/chat/completions"


def generate_response(prompt: str) -> str:
    response = requests.post(
        BASE_API_URL,
        headers={"Authorization": f"Bearer {OPENROUTER_API_KEY}"},
        json={
            "model": MODEL_NAME,
            "messages": [{"role": "user", "content": prompt}],
            "max_tokens": 200,
        },
    )

    response.raise_for_status()
    result = response.json()
    return result["choices"][0]["message"]["content"]


def main():
    prompt = input("Enter your prompt here: ")
    answer = generate_response(prompt)
    print(answer)


if __name__ == "__main__":
    main()
