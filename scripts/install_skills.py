#!/usr/bin/env python3
"""Copy selected skills into a supported local skill directory."""
import argparse, json, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TARGETS = {
    "claude-code": ".claude/skills",
    "opencode": ".opencode/skills",
    "agents-standard": ".agents/skills",
    "knowledge-pack": "dist/knowledge-pack/skills",
}
def main():
    parser = argparse.ArgumentParser(description="Install AI Creator Toolkit skills")
    parser.add_argument("--target", required=True, choices=[*TARGETS, "all"])
    parser.add_argument("--skills", help="Comma-separated skill IDs; default: all")
    parser.add_argument("--project-dir", default=".", help="Destination project directory")
    args = parser.parse_args()
    catalog = json.loads((ROOT / "toolkit.json").read_text(encoding="utf-8"))
    known = {x["id"] for x in catalog["skills"]}
    selected = [x.strip() for x in args.skills.split(",")] if args.skills else sorted(known)
    unknown = set(selected) - known
    if unknown:
        parser.error("Unknown skill(s): " + ", ".join(sorted(unknown)))
    targets = list(TARGETS) if args.target == "all" else [args.target]
    project = Path(args.project_dir).expanduser().resolve()
    for target in targets:
        dest_root = project / TARGETS[target]
        dest_root.mkdir(parents=True, exist_ok=True)
        for skill in selected:
            src = ROOT / "skills" / skill
            dst = dest_root / skill
            if dst.exists():
                shutil.rmtree(dst)
            shutil.copytree(src, dst)
            print(f"[{target}] installed {skill} -> {dst}")
    print("Done. Restart/reload the target assistant if required.")
if __name__ == "__main__":
    main()
