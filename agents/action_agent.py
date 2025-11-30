from typing import List, Dict
from loguru import logger
import json

PROMPT = """Extract action items as JSON array:
[{ "task":"...", "owner":"...", "due_date": "..."}]
Transcript:
{transcript}
"""

def extract_actions(segments, llm_client):
    transcript_text = "\n".join([s['text'] for s in segments])
    prompt = PROMPT.format(transcript=transcript_text)
    logger.info("ActionAgent: calling LLM to extract actions")
    resp = llm_client.generate(prompt=prompt, max_tokens=400)
    try:
        actions = json.loads(resp.text)
    except Exception:
        actions = []
    return actions
