"""Transcription Agent (demo)
- In the local demo this accepts a pasted transcript string.
- Replace with a streaming STT integration for production.
"""
from typing import List, Dict
from loguru import logger
import time

def transcribe_from_text(transcript_text: str) -> List[Dict]:
    logger.info("TranscriptionAgent: chunking transcript")
    start = time.time()
    lines = [line.strip() for line in transcript_text.splitlines() if line.strip()]
    segments = []
    ts = 0
    for i, line in enumerate(lines):
        segments.append({
            "id": f"seg-{i}",
            "start_ts": ts,
            "end_ts": ts + 5,
            "text": line
        })
        ts += 5
    logger.info(f"TranscriptionAgent: produced {len(segments)} segments in {time.time()-start:.2f}s")
    return segments
