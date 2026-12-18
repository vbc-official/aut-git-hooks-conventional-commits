#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="231"
SKILL_SLUG="aut-git-hooks-conventional-commits"
REPO_URL="https://github.com/vbc-official/aut-git-hooks-conventional-commits.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Repository Stack & Language" "Primary languages (Node/TS, Python, Go, Rust, or polyglot) and existing package manager."
  printf '  - %s: %s\n' "Hook Runner Preference" "Tool choice: `husky` + `lint-staged` (JS/TS), `pre-commit` (Python/polyglot), or `lefthook` (single Go binary)."
  printf '  - %s: %s\n' "Commit & Versioning Convention" "Conventional Commits scopes, SemVer policy (`0.x` vs `1.x`), and changelog grouping rules."
  printf '  - %s: %s\n' "CI Provider" "GitHub Actions, GitLab CI, or Bitbucket Pipelines for server-side enforcement and release tagging."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Declarative hook config (`lefthook.yml`, `.pre-commit-config.yaml`, or `.husky/`)."
  printf '%s\n' "2. [ ] Staged-file linter/formatter + secret-scanning hook enabled."
  printf '%s\n' "3. [ ] `commit-msg` Conventional Commits validation locally and in CI."
  printf '%s\n' "4. [ ] Automated changelog config (`cliff.toml` or release workflow) tested with a dry run."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
