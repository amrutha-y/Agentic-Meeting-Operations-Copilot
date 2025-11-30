from loguru import logger
import json

PROMPT = """List decisions made during the meeting as JSON list:
[{ "decision":"...", "confidence":0.9 }]
Transcript:
{transcript}
"""

def extract_decisions(segments, llm_client):
    transcript_text = "\n".join([s['text'] for s in segments])
    resp = llm_client.generate(prompt=PROMPT.format(transcript=transcript_text), max_tokens=300)
    try:
        return json.loads(resp.text)
    except Exception:
        return []
