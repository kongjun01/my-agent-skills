#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="$(cd "$(dirname "$0")/.." && pwd)"
SKILLS_SRC="${REPO_DIR}/skills"

TARGET_DIRS=(
  "${HOME}/.gemini/config/skills"
  "${HOME}/.codex/skills"
  "${HOME}/.claude/skills"
)

link_skills() {
  for target_root in "${TARGET_DIRS[@]}"; do
    mkdir -p "${target_root}"
    for skill_dir in "${SKILLS_SRC}"/*; do
      [ -d "${skill_dir}" ] || continue
      [ -f "${skill_dir}/SKILL.md" ] || continue
      skill_name="$(basename "${skill_dir}")"
      dest="${target_root}/${skill_name}"
      if [ -L "${dest}" ]; then
        rm "${dest}"
      elif [ -e "${dest}" ]; then
        echo "[skip] ${dest} already exists and is not a symlink (move or remove it manually if you want to link)"
        continue
      fi
      ln -s "${skill_dir}" "${dest}"
      echo "[link] ${dest} -> ${skill_dir}"
    done
  done
}

case "${1:-link}" in
  link)
    link_skills
    ;;
  pull)
    git -C "${REPO_DIR}" pull --rebase
    link_skills
    ;;
  push)
    if [ "$#" -lt 3 ] || [ -z "$2" ]; then
      echo 'Use push "message" file... with explicitly authorized paths.' >&2
      exit 2
    fi
    msg="$2"
    shift 2
    cd "${REPO_DIR}"
    export GIT_LITERAL_PATHSPECS=1
    for file in "$@"; do
      if [ -d "$file" ] || { [ ! -f "$file" ] && ! git ls-files --error-unmatch -- "$file" >/dev/null 2>&1; }; then
        echo "Expected an individual repository file: $file" >&2
        exit 2
      fi
    done
    upstream="$(git rev-parse --abbrev-ref --symbolic-full-name '@{upstream}')"
    if [ "$(git rev-list --count "${upstream}..HEAD")" != 0 ]; then
      echo "Review existing outgoing commits before pushing." >&2
      exit 1
    fi
    if ! git diff --cached --quiet -- "$@"; then
      echo "Selected files have staged edits. Review them before committing." >&2
      exit 1
    fi
    python3 scripts/library.py check
    git add -- "$@"
    git diff --cached --check -- "$@"
    git commit --only -m "${msg}" -- "$@"
    git push
    ;;
  status)
    git -C "${REPO_DIR}" status -sb
    echo "--- Symlinks ---"
    for target_root in "${TARGET_DIRS[@]}"; do
      for skill_dir in "${SKILLS_SRC}"/*; do
        [ -d "${skill_dir}" ] || continue
        skill_name="$(basename "${skill_dir}")"
        dest="${target_root}/${skill_name}"
        if [ -L "${dest}" ]; then
          echo "OK   ${dest} -> $(readlink "${dest}")"
        else
          echo "MISS ${dest}"
        fi
      done
    done
    ;;
  *)
    echo "Usage: $0 {link|pull|push <commit-msg> <file>...|status}"
    exit 1
    ;;
esac
