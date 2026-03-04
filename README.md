# Multi-Model Chat Assistant

A small Python project scaffold for building a chat assistant that can talk to multiple LLM providers from a unified interface.

## Project structure

- `app.py` — main entrypoint; wire up your CLI, web server, or other interface here.
- `llm_clients.py` — abstractions and factory for different LLM provider clients.
- `utils.py` — shared helpers (logging, message formatting, etc.).
- `.env` — your local environment variables (API keys). **Do not commit real secrets.**
- `.env.example` — template for `.env` with placeholder values.
- `requirements.txt` — Python dependencies.

## Getting started

1. **Create and activate a virtual environment** (optional but recommended):

   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # On Windows (PowerShell)
   ```

2. **Install dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment variables**:

   - Copy `.env.example` to `.env`.
   - Fill in your actual API keys.

4. **Run the app**:

   ```bash
   python app.py
   ```

From here, extend `app.py`, `llm_clients.py`, and `utils.py` to implement your desired behavior.

