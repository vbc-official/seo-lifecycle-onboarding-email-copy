# Behavior-Triggered Onboarding, Activation, and Win-Back Emails (Chuỗi email Onboarding, kích hoạt và kéo lại người dùng theo hành vi)

> **Category / Danh mục:** SEO, Content & Copywriting | **Repository:** `vbc-official/seo-lifecycle-onboarding-email-copy` | **License:** MIT

- **EN:** Designs behavior-triggered SaaS lifecycle email sequences across welcome, activation nudges, trial conversion, and churn win-back based on real user product events.
- **VI:** **Chuỗi email Onboarding, kích hoạt và kéo lại người dùng theo hành vi** - Thiết kế chuỗi email vòng đời SaaS kích hoạt theo hành vi sản phẩm thực tế cho các giai đoạn chào mừng, thúc đẩy kích hoạt, chuyển đổi dùng thử và giữ chân khách rời bỏ.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Behavior-Triggered Onboarding, Activation, and Win-Back Emails** (**Chuỗi email Onboarding, kích hoạt và kéo lại người dùng theo hành vi**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Building an onboarding email sequence for new free-trial or freemium signups.
- Reducing day-1 to day-7 drop-off where users create an account but never complete the core 'aha' action.
- Creating trial-ending conversion emails and post-cancellation win-back campaigns.
- Replacing time-only drip sequences with event-aware conditional messaging.

**Sample Prompts (EN / VI):**
- *"Use `seo-lifecycle-onboarding-email-copy` to execute Behavior-Triggered Onboarding, Activation, and Win-Back Emails for my current project."*
- *"Áp dụng skill `seo-lifecycle-onboarding-email-copy` (Chuỗi email Onboarding, kích hoạt và kéo lại người dùng theo hành vi) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Behavior-Triggered Onboarding, Activation, and Win-Back Emails."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Trigger emails on what the user actually did or did not do in the product, not blind calendar timers.
- Each email has exactly ONE job and ONE primary CTA driving the user to their next milestone.
- Write like a helpful human teammate in clean, plain-text-leaning layouts rather than noisy marketing brochures.
- Always include suppression rules so users who already activated do not receive 'Please finish setup' nudges.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Activation Milestone ('Aha' Moment)** | The exact in-app event(s) that correlate with long-term retention (for example, 'connected data source + invited 1 teammate'). |
| **Trial / Plan Structure** | Free tier vs. 14-day trial rules, upgrade triggers, and common friction points. |
| **Available Event Signals** | Product analytics / CDP events available in the ESP (`signup`, `project_created`, `plan_expired`, `canceled`). |
| **Sender Persona & Support Links** | Founder/CSM sender identity, help docs, quickstart video, and booking link. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Activation Milestone ('Aha' Moment)": "<The exact in-app event(s) that correlate with lo>",
  "Trial / Plan Structure": "<Free tier vs. 14-day trial rules, upgrade trigge>",
  "Available Event Signals": "<Product analytics / CDP events available in the >",
  "Sender Persona & Support Links": "<Founder/CSM sender identity, help docs, quicksta>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Map the Lifecycle State Machine
  - Define entry triggers, goal/exit events, and suppression conditions for Welcome, Activation Nudge, Trial Conversion, and Win-Back tracks.
  - Ensure a user completing the activation milestone immediately exits the nudge branch.

### Step 2: Draft the Immediate Welcome Email (T+0)
  - Confirm account creation, restate the core outcome, and give one ultra-clear 2-minute first step.
  - Include a genuine reply-able question ('What are you hoping to accomplish first?').

### Step 3: Write Behavior-Based Activation Nudges
  - Create targeted nudges for incomplete setup states (for example, 'Signed up but did not import data after 24h') with a 3-step micro-guide or GIF.
  - Celebrate milestone completion with a brief 'You're live - here is your next power feature' note.

### Step 4: Craft Trial-to-Paid Conversion Emails
  - Send a value-recap + case-study proof email mid-trial, a transparent 3-day-left reminder, and a final-day urgency note.
  - Offer an easy path to extend trial or ask a blocking question if they are not ready.

### Step 5: Build Churn & Win-Back Sequences
  - Trigger a lightweight feedback check 7 days after cancellation, and a product-update win-back 45-60 days later.
  - Measure activation rate lift against a holdout/control group where possible.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- One-Goal Rule: 1 email = 1 user state = 1 primary CTA link.
- Suppression Rule: Never send 'Finish Step X' if `step_x_completed == true`.
- Email Length: Keep onboarding and nudge emails between 75 and 160 words for fast mobile reading.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Sending 'Here are 12 features you can try' on Day 1, overwhelming new signups into inaction.
- [!] Sending trial-upgrade pitches to users who have not even logged in once.
- [!] Using `noreply@` sender addresses that block high-intent customer questions.

### Verification Checklist
- [ ] Lifecycle flow diagram specifying triggers, delays, suppression rules, and exit goals.
- [ ] Complete email copy deck (Welcome, 2-3 Activation Nudges, Milestone Congrats, 3 Trial-Conversion, 2 Win-Back).
- [ ] Subject lines, preview text, and dynamic personalization variable tags.
- [ ] QA checklist for event triggers, link tracking, and dark-mode plain-text readability.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/seo-lifecycle-onboarding-email-copy.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\seo-lifecycle-onboarding-email-copy` (Windows) or `~/.gemini/config/plugins/seo-lifecycle-onboarding-email-copy` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/seo-lifecycle-onboarding-email-copy/` into `.agents/skills/seo-lifecycle-onboarding-email-copy` or `.claude/skills/seo-lifecycle-onboarding-email-copy`.

### Repository Layout / Cấu trúc tệp
```text
seo-lifecycle-onboarding-email-copy/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/seo-lifecycle-onboarding-email-copy/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
