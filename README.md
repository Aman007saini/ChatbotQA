# Simple AI Q&A Bot (CLI)

This is a tiny AI-powered command-line Q&A bot. It prefers to call an external API (Hugging Face or OpenAI) when an API key is provided via environment variables. If no API key is present it falls back to a simple offline responder so you can run and test it without network access.

What I did (documenting steps, attempts, and choices)
- Created a minimal Python project with a CLI and a small test suite.
- Implemented API hooks for Hugging Face and OpenAI (requests-based). These are optional and require API tokens.
- Implemented a deterministic offline fallback so the app is usable without installing dependencies or having network access.

Files added
- `qabot/bot.py` - core QABot implementation (API + fallback)
- `qabot/cli.py` - simple interactive command-line interface
- `tests/test_bot.py` - unittest-based tests for fallback behavior
- `.gitignore` - common ignores
- `.env.example` - example env file showing API key names
- `requirements.txt` - convenience (requests listed if you want API mode)

Quick start (Windows PowerShell)

1) Install Python (3.8+ recommended)
   - Go to https://python.org and download the Windows installer
   - During installation, check "Add Python to PATH"

2) Create a virtual environment (optional but recommended)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
``` 

3) (Optional) Install `requests` to enable API mode

```powershell
python -m pip install -r requirements.txt
```

Streamlit UI

After installing requirements you can run a tiny web UI:

```powershell
streamlit run app.py
```

Open the URL printed by Streamlit (usually http://localhost:8501) and ask questions in the web UI.

4) Run the bot (offline fallback mode)

```powershell
python -m qabot.cli
```

5) Run tests (uses stdlib unittest; no extra installs required)

```powershell
python -m unittest discover -v
```

Environment variables
- To use Hugging Face Inference API set `HF_API_KEY` or `HUGGINGFACE_API_TOKEN`.
- To use OpenAI set `OPENAI_API_KEY`.
- To use Euri set `EURI_API_KEY` and optionally `EURI_API_URL` (the project will use a sensible default if you don't set the URL).

What I would improve next (if I had more time)
- Add richer prompts and better model selection for API calls
- Add throttling, retries and better error handling for API failures
- Add a GitHub Actions workflow to run tests on every push

Notes and failures during development
- I implemented both HF and OpenAI call paths but did not run network calls in the automated tests to keep this demo runnable offline.
- If you try API mode and see errors, check your API key and quota; the CLI will show the raw error returned.

Enjoy — try asking the bot "What time is it?" or "Hello" to exercise the fallback.
