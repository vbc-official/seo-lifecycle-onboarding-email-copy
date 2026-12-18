import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
