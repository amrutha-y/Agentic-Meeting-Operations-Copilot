import json
from pathlib import Path
from loguru import logger

MEMORY_FILE = Path('memory/meeting_memory.json')
MEMORY_FILE.parent.mkdir(exist_ok=True, parents=True)
if not MEMORY_FILE.exists():
    MEMORY_FILE.write_text('[]')

class MemoryBank:
    def append_meeting(self, summary):
        data = json.loads(MEMORY_FILE.read_text())
        data.append(summary)
        MEMORY_FILE.write_text(json.dumps(data, indent=2))
        logger.info('MemoryBank: appended meeting')
    def query(self, q):
        data = json.loads(MEMORY_FILE.read_text())
        return [m for m in data if q.lower() in json.dumps(m).lower()]
