import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from dotenv import load_dotenv
from chatbot import ContextWindowChatBot

load_dotenv()

print("=== Groq Context Window Chat Bot - Verification ===")
print(f"API Key loaded: {'Yes' if os.getenv('GROQ_API_KEY') else 'No'}")

bot = ContextWindowChatBot()
print(f"Model: {bot.model}")
print(f"Max Context Tokens: {bot.max_context_tokens}")

info = bot.get_context_info()
print(f"Context: {info['total_tokens']}/{info['max_tokens']} tokens ({info['usage_percent']}%)")
print(f"Messages: {info['message_count']}")

print("\nSending test message...")
response = bot.chat("Hello! Please respond with 'Hello from Groq!'")
print(f"Bot response: {response}")

info2 = bot.get_context_info()
print(f"Context after: {info2['total_tokens']}/{info2['max_tokens']} tokens")

print("\n=== Verification Complete ===")