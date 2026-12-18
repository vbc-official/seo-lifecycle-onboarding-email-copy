#!/usr/bin/env python3
"""Python runner and input validator for seo-lifecycle-onboarding-email-copy."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "316",
  "slug": "seo-lifecycle-onboarding-email-copy",
  "title": "Behavior-Triggered Onboarding, Activation, and Win-Back Emails",
  "description": "Designs behavior-triggered SaaS lifecycle email sequences across welcome, activation nudges, trial conversion, and churn win-back based on real user product events.",
  "category": "SEO, Content & Copywriting",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Activation Milestone ('Aha' Moment)",
      "detail": "The exact in-app event(s) that correlate with long-term retention (for example, 'connected data source + invited 1 teammate')."
    },
    {
      "field": "Trial / Plan Structure",
      "detail": "Free tier vs. 14-day trial rules, upgrade triggers, and common friction points."
    },
    {
      "field": "Available Event Signals",
      "detail": "Product analytics / CDP events available in the ESP (`signup`, `project_created`, `plan_expired`, `canceled`)."
    },
    {
      "field": "Sender Persona & Support Links",
      "detail": "Founder/CSM sender identity, help docs, quickstart video, and booking link."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Map the Lifecycle State Machine",
      "actions": [
        "Define entry triggers, goal/exit events, and suppression conditions for Welcome, Activation Nudge, Trial Conversion, and Win-Back tracks.",
        "Ensure a user completing the activation milestone immediately exits the nudge branch."
      ]
    },
    {
      "stepTitle": "Draft the Immediate Welcome Email (T+0)",
      "actions": [
        "Confirm account creation, restate the core outcome, and give one ultra-clear 2-minute first step.",
        "Include a genuine reply-able question ('What are you hoping to accomplish first?')."
      ]
    },
    {
      "stepTitle": "Write Behavior-Based Activation Nudges",
      "actions": [
        "Create targeted nudges for incomplete setup states (for example, 'Signed up but did not import data after 24h') with a 3-step micro-guide or GIF.",
        "Celebrate milestone completion with a brief 'You're live - here is your next power feature' note."
      ]
    },
    {
      "stepTitle": "Craft Trial-to-Paid Conversion Emails",
      "actions": [
        "Send a value-recap + case-study proof email mid-trial, a transparent 3-day-left reminder, and a final-day urgency note.",
        "Offer an easy path to extend trial or ask a blocking question if they are not ready."
      ]
    },
    {
      "stepTitle": "Build Churn & Win-Back Sequences",
      "actions": [
        "Trigger a lightweight feedback check 7 days after cancellation, and a product-update win-back 45-60 days later.",
        "Measure activation rate lift against a holdout/control group where possible."
      ]
    }
  ],
  "rules": [
    "One-Goal Rule: 1 email = 1 user state = 1 primary CTA link.",
    "Suppression Rule: Never send 'Finish Step X' if `step_x_completed == true`.",
    "Email Length: Keep onboarding and nudge emails between 75 and 160 words for fast mobile reading."
  ],
  "pitfalls": [
    "Sending 'Here are 12 features you can try' on Day 1, overwhelming new signups into inaction.",
    "Sending trial-upgrade pitches to users who have not even logged in once.",
    "Using `noreply@` sender addresses that block high-intent customer questions."
  ],
  "checklist": [
    "Lifecycle flow diagram specifying triggers, delays, suppression rules, and exit goals.",
    "Complete email copy deck (Welcome, 2-3 Activation Nudges, Milestone Congrats, 3 Trial-Conversion, 2 Win-Back).",
    "Subject lines, preview text, and dynamic personalization variable tags.",
    "QA checklist for event triggers, link tracking, and dark-mode plain-text readability."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
