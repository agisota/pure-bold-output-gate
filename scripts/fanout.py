#!/usr/bin/env python3
from __future__ import annotations
import argparse
import os
from pathlib import Path

SLUGS = [
    'critic-agent','self-critique','reflect-critique-revise','multi-model-critique','peer-review',
    'critical-code-reviewer','iterative-code-review','self-review','task-review-workflow','design-critique',
    'deslop-the-copy','clear-writing','writing-style-iterator','style-guide-generator','evidence-gate',
    'evidence-gap-mapper','counter-evidence-hunter','evidence-first-research','claim-verifier','writing-credibility-auditor',
    'evidence-url-verifier','ux-qa-gate','screenshot-ux-auditor','ux-writing','steve-krug-ux-audit','ux-baseline-check',
    'pure-bold-output-gate',
]

def roots(home: Path) -> list[Path]:
    return [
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

def link_skill(src: Path, dst: Path) -> str:
    if dst.is_symlink():
        if dst.exists() and dst.resolve() == src.resolve():
            return 'ok'
        dst.unlink()
    elif dst.exists():
        # Non-destructive by default: keep existing real directories/files.
        # They still validate as installed if they contain SKILL.md.
        if (dst/'SKILL.md').exists():
            return 'existing-dir-kept'
        raise RuntimeError(f'target exists but is not a skill: {dst}')
    os.symlink(src, dst, target_is_directory=True)
    return 'linked'

def main() -> None:
    ap = argparse.ArgumentParser(description='Fan out pure-bold skill pack from canonical root to local CLI roots.')
    ap.add_argument('--canonical', default=str(Path.home()/'.codex/skills'))
    args = ap.parse_args()
    canonical = Path(args.canonical).expanduser().resolve()
    home = Path.home()
    for slug in SLUGS:
        src = canonical/slug
        if not (src/'SKILL.md').exists():
            raise SystemExit(f'missing canonical skill: {src}/SKILL.md')
    for root in roots(home):
        root.mkdir(parents=True, exist_ok=True)
        for slug in SLUGS:
            action = link_skill(canonical/slug, root/slug)
            print(f'{root}/{slug}: {action}')

if __name__ == '__main__':
    main()
