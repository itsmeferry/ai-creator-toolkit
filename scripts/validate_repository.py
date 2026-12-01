#!/usr/bin/env python3
"""Validate required files, skill metadata, and original source preservation."""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
errors=[]
def require(path):
    if not (ROOT/path).is_file(): errors.append(f"Missing: {path}")
for p in ["README.md","AGENTS.md","GEMINI.md","toolkit.json","LICENSE-NOTICE.md",
          "SECURITY.md","docs/SKILL-CATALOG.md","docs/INSTALLATION.md",
          "platforms/gemini/README.md","platforms/chatgpt/README.md",
          "platforms/ai-studio/README.md","scripts/install_skills.py"]:
    require(p)
data=json.loads((ROOT/"toolkit.json").read_text(encoding="utf-8"))
for item in data["skills"]:
    p=ROOT/item["path"]
    if not p.is_file(): errors.append(f"Missing skill: {item['path']}"); continue
    content=p.read_text(encoding="utf-8")
    if not content.startswith("---\n") or "\nname:" not in content or "\ndescription:" not in content:
        errors.append(f"Invalid frontmatter: {item['path']}")
    for extra in ["examples.md","EVALUATION.md"]:
        if not (p.parent/extra).is_file(): errors.append(f"Missing {p.parent/extra}")
originals=list((ROOT/"docs"/"original").rglob("*.txt"))
if len(originals) != 10: errors.append(f"Expected 10 preserved source docs; found {len(originals)}")
if errors:
    print("VALIDATION FAILED")
    print("\n".join("- "+e for e in errors))
    sys.exit(1)
print(f"VALIDATION PASSED: {len(data['skills'])} skills, {len(originals)} original source documents.")
