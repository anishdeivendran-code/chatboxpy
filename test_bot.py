import sys
sys.path.insert(0, 'c:\\Users\\D.D.Anish\\OneDrive\\Pictures\\chatbot')

from chatbot import ContextWindowChatBot

print("Testing bot initialization...")
bot = ContextWindowChatBot()
print(f"SUCCESS: Bot initialized!")
print(f"Model: {bot.model}")
print(f"Max context tokens: {bot.max_context_tokens}")
info = bot.get_context_info()
print(f"Context info: {info}")
print("Test complete!")