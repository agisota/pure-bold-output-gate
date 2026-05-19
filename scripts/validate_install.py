#!/usr/bin/env python3
from __future__ import annotations
import argparse
from pathlib import Path

SLUGS = [
    'critic-agent','self-critique','reflect-critique-revise','multi-model-critique','peer-review',
    'critical-code-reviewer','iterative-code-review','self-review','task-review-workflow','design-critique',
    'deslop-the-copy','clear-writing','writing-style-iterator','style-guide-generator','evidence-gate',
    'evidence-gap-mapper','counter-evidence-hunter','evidence-first-research','claim-verifier','writing-credibility-auditor',
    'evidence-url-verifier','ux-qa-gate','screenshot-ux-auditor','ux-writing','steve-krug-ux-audit','ux-baseline-check',
    'pure-bold-output-gate',
]

def roots(home: Path, canonical: Path) -> list[Path]:
    return [
        canonical,
        home/'.claude/skills',
        home/'.config/opencode/skills',
        home/'.local/state/opencode-runtime-home/.config/opencode/skills',
        home/'.gemini/skills',
        home/'.kimi/skills',
        home/'.droid/skills',
        home/'.hermes/skills',
        home/'.rox/skills',
        home/'.config/agents/skills',
        home/'.agents/skills',
        home/'.agents/skills.shared-archive',
    ]

def main() -> None:
    ap = argparse.ArgumentParser(description='Validate installed pure-bold skill pack across local roots.')
    ap.add_argument('--canonical', default=str(Path.home()/'.codex/skills'))
    args = ap.parse_args()
    canonical = Path(args.canonical).expanduser().resolve()
    home = Path.home()
    failed = False
    print('| Root | Present | Missing | Broken selected symlinks |')
    print('|---|---:|---:|---:|')
    for root in roots(home, canonical):
        present = 0
        missing = []
        broken = []
        for slug in SLUGS:
            p = root/slug
            if (p/'SKILL.md').exists():
                present += 1
            else:
                missing.append(slug)
            if p.is_symlink() and not p.exists():
                broken.append(slug)
        print(f'| `{root}` | {present}/{len(SLUGS)} | {len(missing)} | {len(broken)} |')
        failed = failed or bool(missing or broken)
    if failed:
        raise SystemExit(1)

if __name__ == '__main__':
    main()
