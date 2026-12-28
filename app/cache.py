"""Saves web results on disk, so asking for the same thing again costs no Tavily credits."""

import hashlib
import json
import time
from pathlib import Path

FOLDER = Path(__file__).parent.parent / ".cache"
MAX_AGE = 7 * 24 * 60 * 60  # 7 days in seconds. After that we ask the web again

calls = {"web": 0, "saved": 0}  # counted since the program started


def saved_or_fetch(kind: str, key: str, fetch, good=lambda result: result is not None):
    """Return the saved result, or call fetch() and save what it gives, if it is good."""
    file = FOLDER / f"{kind}-{hashlib.sha256(key.lower().strip().encode()).hexdigest()[:16]}.json"
    if file.exists() and time.time() - file.stat().st_mtime < MAX_AGE:
        calls["saved"] += 1
        return json.loads(file.read_text())["result"]
    calls["web"] += 1
    result = fetch()
    if good(result):
        FOLDER.mkdir(exist_ok=True)
        file.write_text(json.dumps({"key": key, "result": result}))
    return result
