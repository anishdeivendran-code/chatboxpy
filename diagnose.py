import sys
import os

results = []
results.append("=== Groq Chat Bot Diagnostic ===")
results.append(f"Python version: {sys.version}")
results.append(f"Python executable: {sys.executable}")
results.append(f"Working directory: {os.getcwd()}")

# Check if .env exists
env_path = os.path.join(os.getcwd(), '.env')
results.append(f".env exists: {os.path.exists(env_path)}")

if os.path.exists(env_path):
    with open(env_path, 'r') as f:
        content = f.read()
        has_key = 'GROQ_API_KEY=' in content and len(content.split('GROQ_API_KEY=')[1].split('\n')[0].strip()) > 10
        results.append(f"API key configured: {has_key}")

# Check packages
for pkg in ['groq', 'tiktoken', 'dotenv']:
    try:
        __import__(pkg)
        results.append(f"Package {pkg}: INSTALLED")
    except ImportError as e:
        results.append(f"Package {pkg}: MISSING - {e}")

# Try to import chatbot
try:
    from chatbot import ContextWindowChatBot
    results.append("Import chatbot.py: OK")
except Exception as e:
    results.append(f"Import chatbot.py: FAILED - {e}")

# Try to initialize bot
try:
    bot = ContextWindowChatBot()
    results.append("Initialize bot: OK")
    info = bot.get_context_info()
    results.append(f"Context info: {info}")
except Exception as e:
    results.append(f"Initialize bot: FAILED - {e}")

# Write results
with open('diagnostic_results.txt', 'w') as f:
    f.write('\n'.join(results))

print("Diagnostic complete. Check diagnostic_results.txt")