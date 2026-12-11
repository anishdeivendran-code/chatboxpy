import os, sys
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    print("ERROR: No API key found")
    sys.exit(1)

print(f"API Key: {api_key[:15]}...")
print(f"Model: llama-3.1-8b-instant")

client = Groq(api_key=api_key)

try:
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": "Hello, say hi back!"}],
        max_tokens=50,
    )
    print(f"Response: {response.choices[0].message.content}")
    print("SUCCESS: Chat bot is working!")
except Exception as e:
    print(f"ERROR: {e}")