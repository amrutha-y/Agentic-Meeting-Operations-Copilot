from typing import List, Dict
from loguru import logger
import json

PROMPT_TEMPLATE = """You are a meeting summarizer. Given transcript, produce JSON:
{ "title": "...", "key_points": ["..."], "notes": "...", "tags": [] }
Transcript:
{transcript}
"""

def summarize_meeting(segments, llm_client):
    transcript_text = "\n".join([s['text'] for s in segments])
    prompt = PROMPT_TEMPLATE.format(transcript=transcript_text)
    logger.info("NotesAgent: calling LLM (or dummy) to summarize")
    resp = llm_client.generate(prompt=prompt, max_tokens=600)
    try:
        summary = json.loads(resp.text)
    except Exception:
        summary = {"title": "Meeting", "key_points": [], "notes": resp.text, "tags": []}
    return summary
