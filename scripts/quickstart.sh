#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="316"
SKILL_SLUG="seo-lifecycle-onboarding-email-copy"
REPO_URL="https://github.com/vbc-official/seo-lifecycle-onboarding-email-copy.git"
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
  printf '  - %s: %s\n' "Activation Milestone ('Aha' Moment)" "The exact in-app event(s) that correlate with long-term retention (for example, 'connected data source + invited 1 teammate')."
  printf '  - %s: %s\n' "Trial / Plan Structure" "Free tier vs. 14-day trial rules, upgrade triggers, and common friction points."
  printf '  - %s: %s\n' "Available Event Signals" "Product analytics / CDP events available in the ESP (`signup`, `project_created`, `plan_expired`, `canceled`)."
  printf '  - %s: %s\n' "Sender Persona & Support Links" "Founder/CSM sender identity, help docs, quickstart video, and booking link."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Lifecycle flow diagram specifying triggers, delays, suppression rules, and exit goals."
  printf '%s\n' "2. [ ] Complete email copy deck (Welcome, 2-3 Activation Nudges, Milestone Congrats, 3 Trial-Conversion, 2 Win-Back)."
  printf '%s\n' "3. [ ] Subject lines, preview text, and dynamic personalization variable tags."
  printf '%s\n' "4. [ ] QA checklist for event triggers, link tracking, and dark-mode plain-text readability."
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
