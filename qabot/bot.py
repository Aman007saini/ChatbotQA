import os
import json
import requests
from typing import Optional
from dotenv import load_dotenv, find_dotenv

# Load .env reliably from the project (find_dotenv will search upwards)
load_dotenv(find_dotenv())
class QABot:
    def __init__(
        self,
        euri_key: Optional[str] = None,
        euri_url: Optional[str] = None,
    ):

        self.euri_key = euri_key or os.getenv("EURI_API_KEY")
        # allow override of the endpoint URL via EURI_API_URL env var
        # default to the chat/completions example endpoint you provided
        self.euri_url = euri_url or os.getenv("EURI_API_URL") or "https://api.euron.one/api/v1/euri/chat/completions"

    def answer(self, question: str) -> str:
        question = (question or "").strip()
        if not question:
            return "Please ask a question."

        # Try Euri if token present
        if self.euri_key:
            try:
                return self._call_euri(question)
            except Exception as e:
                print(f"Euri call failed: {e}")

        # Offline fallback
        return self._fallback_answer(question)

    # Hugging Face and OpenAI methods removed — this bot supports Euri + offline fallback.

    def _call_euri(self, question: str) -> str:
        """Call Euri using the chat/completions-style API from your example.

        This sends a single-user message and attempts to parse common response shapes.
        """
        url = self.euri_url
        headers = {"Authorization": f"Bearer {self.euri_key}", "Content-Type": "application/json"}
        payload = {
            "messages": [{"role": "user", "content": question}],
            "model": "gpt-4.1-nano",
            "max_tokens": 512,
            "temperature": 0.7,
        }

        resp = requests.post(url, headers=headers, json=payload, timeout=20)
        resp.raise_for_status()
        data = resp.json()

        # Parse common shapes:
        # 1) { choices: [ { message: { content: '...' } } ] }
        # 2) { choices: [ { text: '...' } ] }
        # 3) { answer: '...' }
        if isinstance(data, dict):
            choices = data.get("choices")
            if isinstance(choices, list) and choices:
                first = choices[0]
                # new-style chat choice
                msg = first.get("message") if isinstance(first, dict) else None
                if isinstance(msg, dict) and "content" in msg:
                    return str(msg["content"]).strip()
                # older text field
                text = first.get("text") if isinstance(first, dict) else None
                if text:
                    return str(text).strip()

            # fallback to other common fields
            if "answer" in data:
                return str(data["answer"]).strip()
            if "data" in data and isinstance(data["data"], dict):
                # maybe data.answer or data.choices
                d = data["data"]
                if "answer" in d:
                    return str(d["answer"]).strip()
                if "choices" in d and isinstance(d["choices"], list) and d["choices"]:
                    first = d["choices"][0]
                    msg = first.get("message") if isinstance(first, dict) else None
                    if isinstance(msg, dict) and "content" in msg:
                        return str(msg["content"]).strip()
                    text = first.get("text") if isinstance(first, dict) else None
                    if text:
                        return str(text).strip()

        # Last resort: return compact JSON string
        try:
            return json.dumps(data)
        except Exception:
            return str(data)

    def _fallback_answer(self, question: str) -> str:
        """A tiny deterministic offline reply generator."""
        q = question.lower()
        # trivial rules
        if any(x in q for x in ["hello", "hi", "hey"]):
            return "Hello! I'm a tiny offline QA bot. Ask me anything simple or set an API key to enable online answers."
        if "time" in q:
            from datetime import datetime

            return f"I can't access the real clock in offline mode, but local time would be: {datetime.now().isoformat()}"
        if "your name" in q or "who are you" in q:
            return "I'm QABot, a demo AI Q&A bot."
        if "help" in q:
            return "Type a question. Set EURI_API_KEY in your environment to enable online answers via Euri." 
        # fallback echo with suggestion
        short = (question[:240] + "...") if len(question) > 240 else question
        return f"(offline) You asked: {short} — I don't have network access. Try asking something factual or set an API key."


if __name__ == "__main__":
    bot = QABot()
    while True:
        try:
            q = input("Ask> ")
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye")
            break
        print(bot.answer(q))
