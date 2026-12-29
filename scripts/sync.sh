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
    msg="${2:-chore(skills): update design playbook}"
    git -C "${REPO_DIR}" add -A
    if git -C "${REPO_DIR}" diff --cached --quiet; then
      echo "No changes to commit."
    else
      git -C "${REPO_DIR}" commit -m "${msg}"
    fi
    git -C "${REPO_DIR}" push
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
    echo "Usage: $0 {link|pull|push [commit-msg]|status}"
    exit 1
    ;;
esac
