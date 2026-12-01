from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
required = [
    "README.md", "AGENTS.md", "GEMINI.md",
    "agents/peneliti.md", "agents/penulis.md", "agents/pemeriksa.md",
    "skills/researcher/SKILL.md",
    "skills/script-writer/SKILL.md",
    "skills/fact-checker/SKILL.md",
    "skills/youtube-content/SKILL.md",
    "skills/prompt-architect/SKILL.md",
    "platforms/gemini/README.md",
    "platforms/chatgpt/README.md",
    "platforms/ai-studio/README.md",
]
missing = [item for item in required if not (ROOT / item).is_file()]
source_docs = list((ROOT / "docs/original").rglob("*.txt"))
print(f"Original source documents: {len(source_docs)}")
if missing:
    print("Missing required files:")
    for item in missing:
        print(f" - {item}")
    sys.exit(1)
if len(source_docs) != 10:
    print("Expected 10 original text documents; check docs/original.")
    sys.exit(1)
print("Repository structure: OK")
