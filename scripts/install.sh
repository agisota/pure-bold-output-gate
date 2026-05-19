#!/usr/bin/env bash
set -euo pipefail

usage() {
  cat <<'USAGE'
Usage: scripts/install.sh [--no-related] [--no-fanout] [--canonical ROOT]

Installs pure-bold-output-gate into Codex-compatible skill roots.

Defaults:
  canonical root: $HOME/.codex/skills
  related skills: installed via clawhub when available
  fanout roots: Claude, OpenCode, OpenCode runtime-home, Gemini, Kimi, Droid,
                 Hermes, ROX, shared agent roots.

Options:
  --no-related       install only the wrapper skill
  --no-fanout        install only into canonical root
  --canonical ROOT   canonical skills directory, default $HOME/.codex/skills
  -h, --help         show this help
USAGE
}

install_related=1
fanout=1
canonical="$HOME/.codex/skills"
while [[ $# -gt 0 ]]; do
  case "$1" in
    --no-related) install_related=0; shift ;;
    --no-fanout) fanout=0; shift ;;
    --canonical) canonical="${2:?missing path after --canonical}"; shift 2 ;;
    -h|--help) usage; exit 0 ;;
    *) echo "Unknown argument: $1" >&2; usage >&2; exit 2 ;;
  esac
done

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
wrapper_src="$repo_root/skills/pure-bold-output-gate"
wrapper_dst="$canonical/pure-bold-output-gate"
mkdir -p "$canonical"
rm -rf "$wrapper_dst"
cp -R "$wrapper_src" "$wrapper_dst"
python3 "$wrapper_dst/scripts/verify_skill.py"

if [[ "$install_related" -eq 1 ]]; then
  if command -v clawhub >/dev/null 2>&1; then
    bash "$wrapper_dst/scripts/install_related_clawhub_skills.sh" "$(dirname "$canonical")" "$(basename "$canonical")"
  else
    echo "WARN: clawhub not found; skipped related skills. Install clawhub or re-run with it on PATH." >&2
  fi
fi

if [[ "$fanout" -eq 1 ]]; then
  python3 "$repo_root/scripts/fanout.py" --canonical "$canonical"
fi

python3 "$repo_root/scripts/validate_install.py" --canonical "$canonical"
