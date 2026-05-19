#!/usr/bin/env bash
set -euo pipefail

usage() {
  cat <<'USAGE'
Usage: install_related_clawhub_skills.sh [WORKDIR] [DIR]

Installs the related critique/evidence/UX/writing skills through clawhub.
Defaults: WORKDIR=$HOME/.codex, DIR=skills.
USAGE
}

if [[ "${1:-}" == "-h" || "${1:-}" == "--help" ]]; then
  usage
  exit 0
fi
WORKDIR="${1:-$HOME/.codex}"
DIR="${2:-skills}"
SLUGS=(
  critic-agent self-critique reflect-critique-revise multi-model-critique peer-review
  critical-code-reviewer iterative-code-review self-review task-review-workflow design-critique
  deslop-the-copy clear-writing writing-style-iterator style-guide-generator evidence-gate
  evidence-gap-mapper counter-evidence-hunter evidence-first-research claim-verifier writing-credibility-auditor
  evidence-url-verifier ux-qa-gate screenshot-ux-auditor ux-writing steve-krug-ux-audit ux-baseline-check
)
for slug in "${SLUGS[@]}"; do
  clawhub --workdir "$WORKDIR" --dir "$DIR" --no-input install "$slug" --force
  test -f "$WORKDIR/$DIR/$slug/SKILL.md"
done
