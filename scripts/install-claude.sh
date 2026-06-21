#!/usr/bin/env bash
set -euo pipefail

SCOPE="user"
PROJECT_PATH="$(pwd)"
FORCE=0
DRY_RUN=0

while [[ $# -gt 0 ]]; do
  case "$1" in
    --scope)
      SCOPE="$2"
      shift 2
      ;;
    --project-path)
      PROJECT_PATH="$2"
      shift 2
      ;;
    --force)
      FORCE=1
      shift
      ;;
    --dry-run)
      DRY_RUN=1
      shift
      ;;
    *)
      echo "Unknown argument: $1" >&2
      exit 1
      ;;
  esac
done

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
SOURCE="${REPO_ROOT}/skills/project-audit-council"

if [[ "${SCOPE}" == "user" ]]; then
  DESTINATION="${HOME}/.claude/skills/project-audit-council"
elif [[ "${SCOPE}" == "project" ]]; then
  DESTINATION="${PROJECT_PATH}/.claude/skills/project-audit-council"
else
  echo "Invalid scope: ${SCOPE}" >&2
  exit 1
fi

echo "[install-claude] Source: ${SOURCE}"
echo "[install-claude] Destination: ${DESTINATION}"
echo "[install-claude] Repository: https://github.com/Munizada/project-audit-council"

if [[ ! -f "${SOURCE}/SKILL.md" ]]; then
  echo "Source skill not found: ${SOURCE}" >&2
  exit 1
fi

if [[ -e "${DESTINATION}" && "${FORCE}" -ne 1 ]]; then
  read -r -p "Destination exists. Overwrite '${DESTINATION}'? [y/N] " answer
  if [[ ! "${answer}" =~ ^([yY]|yes|YES)$ ]]; then
    echo "Installation cancelled." >&2
    exit 1
  fi
fi

if [[ "${DRY_RUN}" -eq 1 ]]; then
  echo "[install-claude] Dry run only. No files were copied."
  echo "Invoke with: /project-audit-council audit this repository in deep mode. Do not modify files."
  exit 0
fi

mkdir -p "$(dirname "${DESTINATION}")"
rm -rf "${DESTINATION}"
cp -R "${SOURCE}" "${DESTINATION}"

echo "[install-claude] Installed Project Audit Council for Claude Code."
echo "Invoke with: /project-audit-council audit this repository in deep mode. Do not modify files."
