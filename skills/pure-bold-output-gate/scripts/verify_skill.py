#!/usr/bin/env python3
from pathlib import Path
import re
import sys

if any(arg in {"-h", "--help"} for arg in sys.argv[1:]):
    print("Usage: verify_skill.py\n\nValidates the pure-bold-output-gate skill structure and required orchestration strings.")
    sys.exit(0)

root = Path(__file__).resolve().parents[1]
skill = root / "SKILL.md"
text = skill.read_text(encoding="utf-8")
required = [
    "name: pure-bold-output-gate",
    "Mandatory Six-Skill Chain",
    "clear-writing",
    "deslop-the-copy",
    "writing-credibility-auditor",
    "evidence-gate",
    "critic-agent",
    "reflect-critique-revise",
    "Artifact type",
    "Do not start by denying",
]
missing = [item for item in required if item not in text]
if missing:
    print("FAIL missing required strings:")
    for item in missing:
        print(f"- {item}")
    sys.exit(1)
if not re.match(r"---\n.*?\n---\n", text, flags=re.S):
    print("FAIL missing YAML frontmatter")
    sys.exit(1)
print(f"PASS {skill}")
