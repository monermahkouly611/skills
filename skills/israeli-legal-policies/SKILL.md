---
name: israeli-legal-policies
description: Draft and integrate Israeli-law-compliant Terms of Use, Privacy Policy, and Cancellation & Return Policy into a digital product (website, app, SaaS, e-commerce store, subscription service), including the UI flows that make them enforceable (clickwrap, consent checkboxes, cancellation link/form, marketing opt-in). Use this skill whenever the user is building, launching, or reviewing a product that serves Israeli users or is run by an Israeli business and mentions terms, תקנון, תנאי שימוש, privacy policy, מדיניות פרטיות, cancellation, returns, refunds, ביטול עסקה, subscriptions, checkout, signup forms, or "legal pages" — even if they don't mention Israeli law explicitly.
---

# Israeli Legal Policies for Digital Products

This skill turns three legal instruments into product deliverables:

1. **Terms of Use** (תקנון / תנאי שימוש) — governed by the Standard Contracts Law, 1982 and the Consumer Protection Law, 1981.
2. **Privacy Policy** (מדיניות פרטיות) — governed by the Privacy Protection Law, 1981 as amended by **Amendment 13 (in force since 14 Aug 2025)**, the Data Security Regulations, 2017, and the Spam Law (Communications Law §30A).
3. **Cancellation & Return Policy** (מדיניות ביטול עסקאות והחזרות) — governed by Consumer Protection Law §§13C–13D, 14C, 14E and the Consumer Protection (Cancellation of Transaction) Regulations, 2010.

A policy that exists only as text is half the job. Israeli courts and regulators look at *how* the user met the policy (clickwrap vs. a buried footer link, a separate marketing checkbox vs. a bundled one, a visible cancellation link vs. a support email). So every run of this skill produces both the documents and the integration.

## Workflow

### 1. Profile the product (ask only what you can't infer)

Collect these facts — they drive which clauses apply. Infer from the codebase or conversation when possible; ask the user for the rest in one batch.

- Business identity: legal name, company/ID number (ח.פ./ע.מ.), address, email, phone.
- Product type: free service / one-time purchase of physical goods / digital content or downloads / SaaS or subscription / services delivered at a date / marketplace.
- Payment model: one-off, recurring, fixed-term with auto-renewal, free trial converting to paid.
- Personal data collected, purposes, recipients (processors, payment provider, analytics, ad networks), whether data leaves Israel, any special-sensitivity data (health, biometric, financial, location, etc.), any AI/automated decision-making.
- Marketing: email/SMS/WhatsApp/push campaigns?
- Audience: consumers vs. businesses; minors allowed?
- Stack: what framework the UI is in, so integration code matches it.

If a fact is unknown and the user isn't available, pick the more protective assumption and mark it with `[TO CONFIRM: …]` in the output.

### 2. Draft the documents

Read only the reference files you need:

| Deliverable | Reference |
|---|---|
| Terms of Use | `references/terms-of-use.md` |
| Privacy Policy | `references/privacy-policy.md` |
| Cancellation & Return Policy | `references/cancellation-policy.md` |
| UI flows and code | `references/ui-integration.md` |
| Final review | `references/launch-checklist.md` |

Drafting principles:
- **Hebrew is the primary version** for Israeli consumers; produce an English version alongside it and add a precedence clause (Hebrew prevails, except for non-Israeli users if the user wants otherwise).
- **Plain, accessible language.** The Privacy Protection Authority reads the notice duty broadly and expects language suited to the audience. Short sections, headings, no walls of legalese.
- **Never draft a clause that waives statutory consumer rights.** Clauses like "no refunds", "we may change terms at any time without notice", "disputes only in Delaware courts", or blanket liability exclusions are presumed unfair under §4 of the Standard Contracts Law and invite class actions. Write the compliant version instead and explain why in a note to the user.
- **Tailor, don't dump.** Leave out clauses for features the product doesn't have (no shipping section for a SaaS, no subscription section for a one-off sale).
- Mark the effective date and keep a version number — the integration stores which version each user accepted.

### 3. Build the integration

Follow `references/ui-integration.md`. Minimum set for any product:
- Footer links to all three documents on every page, plus a **conspicuous "ביטול עסקה" (cancel a transaction) link** on the home page when the product sells to consumers.
- Clickwrap at signup/checkout: an unchecked checkbox + linked documents, button disabled until checked, with the accepted version and timestamp logged server-side.
- A **separate, unchecked** marketing opt-in checkbox, never bundled with the terms.
- Privacy notice link right next to every form that collects personal data.
- A cancellation request form (and for subscriptions, an in-account cancel button) that sends an acknowledgment.

Write the code in the user's stack. If there's a codebase, put the pages and components where the project's conventions say they go.

### 4. Run the launch checklist

Go through `references/launch-checklist.md` and report results as a short table: item, status (✅ / ⚠️ / ❌), what to fix. Keep it to things that actually apply.

### 5. Hand off

Deliver the documents (Hebrew + English), the integration code, and the checklist. Close with a one-line reminder that this is a strong draft based on the law as of the skill's date and should be reviewed by Israeli counsel before launch — say it once, not in every section.

## Things that change — verify when it matters

Law in this area moves. Before finalizing, if web search is available, quickly check for: new Privacy Protection Authority guidance or regulations under Amendment 13, changes to cancellation fees or exclusions, and new rules on subscription auto-renewal/cancellation. The figures in the references are correct as of October 2026.
