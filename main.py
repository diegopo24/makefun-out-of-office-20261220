import os
from pathlib import Path

entry = "I'm away until Monday, but I've left a mug on my space bar so Teams can give you the same level of support."
if not entry.strip() or len(entry) > 200 or len(entry.splitlines()) != 1:
    raise ValueError("Expected one short line")
out = Path(os.environ.get("OUTPUT_DIR") or "/output")
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(entry + "\n", encoding="utf-8")
