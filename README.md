# Agentic Meeting Operations Copilot (Local Demo)
**Track:** Enterprise Agents

## Overview
Local demo of an Agentic Meeting Operations Copilot built with free, easy-to-install libraries.
This repo implements a multi-agent pipeline (transcription stub, notes, action extraction,
decisions, evaluator, workflow tools) and a Streamlit UI for demoing locally.

## Requirements
- Python 3.10+
- Install dependencies:
  ```
  python -m venv .venv
  source .venv/bin/activate   # or .venv\Scripts\activate on Windows
  pip install -r requirements.txt
  ```

## Run locally
```
streamlit run ui/streamlit_app.py
```
Open the Streamlit UI in your browser (http://localhost:8501).

## Notes
- This project uses a dummy LLMClient by default (no API keys).
- To integrate a real LLM (Gemini/OpenAI), implement `providers/llm_client.py`.
- No secrets are included. Use `.env` for any keys if integrating external services.

## Structure
See the `meeting-copilot-full` folder for code: agents, tools, memory, orchestrator, ui.

## Submission Tips
- Add your thumbnail and architecture PNG under `docs/` before submitting.
- Include video link and README text in the competition portal.
