import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from dotenv import load_dotenv
from chatbot import ContextWindowChatBot

load_dotenv()

bot = ContextWindowChatBot()
print(f"Bot initialized: {bot.model}")
print(f"Context: {bot.get_context_info()}")

# Send a test message
response = bot.chat("Hello, can you hear me?")
print(f"Bot response: {response}")

# Write result to file
with open('FINAL_RESULT.txt', 'w') as f:
    f.write(f"Bot response: {response}\n")
    f.write("SUCCESS\n")