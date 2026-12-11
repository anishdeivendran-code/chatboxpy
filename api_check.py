import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

r = client.chat.completions.create(
    model="llama-3.1-8b-instant",
    messages=[{"role": "user", "content": "Say hello in 3 words"}],
    max_tokens=20,
)

with open("api_output.txt", "w") as f:
    f.write("API WORKING!\n")
    f.write(f"Response: {r.choices[0].message.content}\n")