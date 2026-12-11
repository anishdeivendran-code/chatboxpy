import os, sys
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    with open('result.txt', 'w') as f:
        f.write("ERROR: No API key found in .env\n")
    sys.exit(1)

client = Groq(api_key=api_key)

try:
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": "Hello"}],
        max_tokens=50,
    )
    result = response.choices[0].message.content
    with open('result.txt', 'w') as f:
        f.write(f"SUCCESS: {result}\n")
except Exception as e:
    with open('result.txt', 'w') as f:
        f.write(f"ERROR: {str(e)}\n")