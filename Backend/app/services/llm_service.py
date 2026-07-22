import os

from dotenv import load_dotenv
from groq import Groq

from app.prompts.system_prompt import SYSTEM_PROMPT
from app.config.settings import (
    LLM_MODEL,
    TEMPERATURE,
    MAX_TOKENS,
)

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

print("===================================")
print("Groq initialized successfully")
print("===================================")


def ask_llm(prompt: str) -> str:
    """
    Sends a prompt to the configured Large Language Model (Groq)
    and returns the generated response.
    """

    print(f"Received prompt: {prompt}")

    try:
        print("Sending request to Groq...")

        completion = client.chat.completions.create(

            model=LLM_MODEL,

            messages=[

                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                },

                {
                    "role": "user",
                    "content": prompt
                }

            ],

            temperature=TEMPERATURE,

            max_tokens=MAX_TOKENS

        )

        print("Groq replied.")

        return completion.choices[0].message.content

    except Exception as e:

        print("ERROR:", e)

        return f"Groq Error: {str(e)}"