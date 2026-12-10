"""The commit message after a 3 a.m. refactor nobody asked for."""

import os

ENTRY = "refactor: the codebase and I had a long talk at 3 a.m. — it agreed to stop pretending the 2019 helpers were load-bearing, so I set them free"

from pathlib import Path

ENTRY_PATH = Path("/output") / "entry.txt"
ENTRY_PATH.parent.mkdir(parents=True, exist_ok=True)
ENTRY_PATH.write_text(ENTRY, encoding="utf-8")
