#!/usr/bin/env python3
"""List skills declared in toolkit.json."""
import json
from pathlib import Path
root = Path(__file__).resolve().parents[1]
data = json.loads((root / "toolkit.json").read_text(encoding="utf-8"))
for item in data["skills"]:
    print(f'{item["id"]:<20} {item["title"]:<20} {item["path"]}')
