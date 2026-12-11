"""
Context Window Based Groq API Chat Bot

A chat bot that uses the Groq API with intelligent context window management.
Automatically trims older messages when the token count exceeds the limit.
"""

import os
import sys
import tiktoken
from typing import List, Dict, Optional
from dotenv import load_dotenv
from groq import Groq


class ContextWindowChatBot:
    """A chat bot with sliding context window management for Groq API."""

    def __init__(
        self,
        api_key: Optional[str] = None,
        model: str = "llama-3.1-8b-instant",
        max_context_tokens: int = 8000,
        system_prompt: Optional[str] = None,
    ):
        load_dotenv()

        self.api_key = api_key or os.getenv("GROQ_API_KEY")
        if not self.api_key:
            raise ValueError(
                "GROQ_API_KEY not found. Set it in .env file or pass as api_key parameter."
            )

        self.model = model
        self.max_context_tokens = max_context_tokens
        self.system_prompt = system_prompt or (
            "You are a helpful, concise, and friendly AI assistant. "
            "Answer questions clearly and accurately."
        )

        self.client = Groq(api_key=self.api_key)
        self.messages: List[Dict[str, str]] = []
        self._token_encoder = tiktoken.get_encoding("cl100k_base")

        self._add_message("system", self.system_prompt)

        # Test API connection on startup
        self._test_connection()

    def _test_connection(self) -> None:
        """Verify the Groq API connection works before starting."""
        try:
            self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": "ping"}],
                max_tokens=5,
            )
            print("[✓] API connection verified")
        except Exception as e:
            print(f"[!] API connection test failed: {e}")
            print("[!] Please check your API key and internet connection.")

    def _count_tokens(self, text: str) -> int:
        return len(self._token_encoder.encode(text))

    def _count_message_tokens(self, message: Dict[str, str]) -> int:
        tokens = self._count_tokens(message["content"])
        return tokens + 4

    def _get_total_tokens(self) -> int:
        return sum(self._count_message_tokens(msg) for msg in self.messages)

    def _add_message(self, role: str, content: str) -> None:
        self.messages.append({"role": role, "content": content})

    def _trim_context(self) -> None:
        if self._get_total_tokens() <= self.max_context_tokens:
            return

        system_message = self.messages[0]
        conversation = self.messages[1:]

        while conversation and self._get_total_tokens() > self.max_context_tokens:
            conversation.pop(0)
            self.messages = [system_message] + conversation

    def chat(self, user_input: str) -> str:
        self._add_message("user", user_input)
        self._trim_context()

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=self.messages,
                temperature=0.7,
                max_tokens=1024,
                stream=False,
            )

            assistant_response = response.choices[0].message.content
            self._add_message("assistant", assistant_response)
            self._trim_context()

            return assistant_response

        except Exception as e:
            if self.messages and self.messages[-1]["role"] == "user":
                self.messages.pop()
            error_msg = str(e)
            if "401" in error_msg:
                raise RuntimeError("Invalid API key. Please check your GROQ_API_KEY in .env")
            elif "429" in error_msg:
                raise RuntimeError("Rate limit exceeded. Please wait and try again.")
            elif "404" in error_msg:
                raise RuntimeError(f"Model '{self.model}' not found. Check your model name.")
            else:
                raise RuntimeError(f"Error calling Groq API: {e}")

    def clear_context(self) -> None:
        self.messages = [self.messages[0]] if self.messages else []
        if self.messages and self.messages[0]["role"] != "system":
            self._add_message("system", self.system_prompt)

    def get_context_info(self) -> Dict[str, int]:
        return {
            "total_tokens": self._get_total_tokens(),
            "max_tokens": self.max_context_tokens,
            "message_count": len(self.messages),
            "usage_percent": round(
                (self._get_total_tokens() / self.max_context_tokens) * 100, 2
            ),
        }

    def set_system_prompt(self, prompt: str) -> None:
        self.system_prompt = prompt
        self.clear_context()
        self._add_message("system", self.system_prompt)


def main():
    """Run an interactive CLI chat session."""
    print("=" * 60)
    print("  Groq Context Window Chat Bot")
    print("=" * 60)
    print("Commands:")
    print("  /clear   - Clear conversation history")
    print("  /info    - Show context window stats")
    print("  /system  - Change system prompt")
    print("  /quit    - Exit the chat")
    print("=" * 60)

    try:
        bot = ContextWindowChatBot()
    except ValueError as e:
        print(f"\nError: {e}")
        print("\nPlease create a .env file with your GROQ_API_KEY.")
        print("Copy .env.example to .env and add your API key.")
        sys.exit(1)

    print(f"\nModel: {bot.model}")
    print(f"Max Context Tokens: {bot.max_context_tokens}")
    print("\nType your message and press Enter. Type /quit to exit.\n")

    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n\nGoodbye!")
            break

        if not user_input:
            continue

        if user_input.lower() == "/quit":
            print("\nGoodbye!")
            break

        elif user_input.lower() == "/clear":
            bot.clear_context()
            print("\n[Context cleared. Starting fresh conversation.]\n")
            continue

        elif user_input.lower() == "/info":
            info = bot.get_context_info()
            total = info["total_tokens"]
            max_tokens = info["max_tokens"]
            usage = info["usage_percent"]
            count = info["message_count"]
            print(
                f"\n[Context: {total}/{max_tokens} tokens ({usage}%), {count} messages]\n"
            )
            continue

        elif user_input.lower() == "/system":
            new_prompt = input("Enter new system prompt: ").strip()
            if new_prompt:
                bot.set_system_prompt(new_prompt)
                print("\n[System prompt updated.]\n")
            continue

        print("\nBot: ", end="", flush=True)
        try:
            response = bot.chat(user_input)
            print(response + "\n")
        except RuntimeError as e:
            print(f"\nError: {e}\n")


if __name__ == "__main__":
    main()