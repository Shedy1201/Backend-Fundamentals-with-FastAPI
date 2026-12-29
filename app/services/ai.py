
import os

from dotenv import load_dotenv
from openai import OpenAI, AuthenticationError, RateLimitError

load_dotenv()

api_key = os.getenv("OPENROUTER_API_KEY")

if not api_key:
    raise ValueError("OPENROUTER_API_KEY not found in environment variables")

# OpenRouter client
client = OpenAI(
    api_key=api_key,
    base_url="https://openrouter.ai/api/v1"
)

SYSTEM_PROMPT = """
You are a helpful learning assistant.

Explain concepts clearly and use examples when useful.

If the question is unclear, ask for clarification.
"""


def call_llm(user_message: str) -> dict:
    try:
        response = client.chat.completions.create(
            model="openai/gpt-4o-mini",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_message}
            ],
            temperature=0.3,
            max_tokens=700
        )

        answer = response.choices[0].message.content
        tokens_used = response.usage.total_tokens if response.usage else 0

        return {
            "answer": answer or "",
            "model": response.model,
            "tokens_used": tokens_used
        }

    except AuthenticationError:
        return {
            "answer": "Invalid OpenRouter API key. Check your configuration.",
            "model": "error",
            "tokens_used": 0
        }

    except RateLimitError:
        return {
            "answer": "OpenRouter rate limit reached. Please try again later.",
            "model": "rate_limited",
            "tokens_used": 0
        }

    except Exception as error:
        return {
            "answer": f"Unexpected AI service error: {str(error)}",
            "model": "error",
            "tokens_used": 0
        }
