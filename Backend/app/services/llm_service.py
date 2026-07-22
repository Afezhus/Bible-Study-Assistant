import os

from dotenv import load_dotenv
from groq import Groq

from app.prompts.system_prompt import SYSTEM_PROMPT

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

print("===================================")
print("Groq initialized successfully")
print("===================================")


def ask_llm(prompt):

    print("===================================")
    print("Received prompt:", prompt)

    try:

        print("Sending request to Groq...")

        completion = client.chat.completions.create(

            model="llama-3.3-70b-versatile",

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

            temperature=0.2,

            max_tokens=1500

        )

        answer = completion.choices[0].message.content

        print("Groq replied successfully.")
        print("===================================")
        print(answer)
        print("===================================")

        return answer

    except Exception as e:

        print("===================================")
        print("GROQ ERROR")
        print(str(e))
        print("===================================")

        return f"Groq Error: {str(e)}"