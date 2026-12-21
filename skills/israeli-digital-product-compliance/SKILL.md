---
name: "israeli-digital-product-compliance"
description: "Embed Israeli legal-compliance standards (terms of use, privacy/Amendment 13, cancellations & subscriptions, spam law 30A) into any digital product. Use when building signup, checkout, subscriptions, forms, marketing or data collection for Israeli users; terms of use, privacy, cancellations, email marketing, Amendment 13."
---

# Israeli Digital Product Compliance

Purpose: make legal requirements part of the product design instead of an afterthought. Apply this skill while designing features (data model, UI flows, copy), then verify with the checklist at the end. It complements `israeli-legal-policies` (which drafts the policy documents); this skill decides what the *product* must do so those documents are true and enforceable.

This is a technical-legal framework, not legal advice. Statutes and case law change, so before launch tell the user to have an Israeli lawyer approve the final documents and verify every item marked [VERIFY].

## How to use
1. Identify which areas the feature touches (A-D below).
2. Build the required data fields and UI flows into the design, not just the legal text.
3. Flag [VERIFY] items to the user instead of asserting them as settled.
4. Finish by running the checklist and reporting gaps.

## A. Terms of use (standard-form contracts + consumer protection)
Why it matters: terms imposed on consumers fall under the Standard Contracts Law (unfair terms can be voided or changed by the tribunal) and the Consumer Protection Law, which is mandatory (cannot be contracted out of unless the change favors the consumer).
- Use a clickwrap: unchecked checkbox + links to Terms and Privacy at signup/checkout. A footer link alone is weak evidence of assent. [VERIFY Israeli case law; the common-practice rationale comes mainly from US cases]
- Store consent evidence: user id, timestamp, terms version, IP/user agent. Re-ask consent on material changes, with prior notice.
- Governing law and forum: choose Israeli law and Israeli courts for Israeli consumers. A foreign-law or foreign-forum clause may not hold for consumers targeted in Hebrew/NIS (Supreme Court, Agoda matter; also Facebook v. Ben Hemo, Traveljigsaw).
- Avoid blanket liability waivers and rights waivers that contradict mandatory consumer law; limit liability instead of removing it.
- Avoid dark patterns (hidden cancellation, confusing flows): the Consumer Protection Law's misleading-practices rule is read to cover them.

## B. Privacy (Protection of Privacy Law, Amendment 13, in force 14 Aug 2025)
- Enforcement is real: the PPA has administrative fines (first fine under Amendment 13: NIS 256,000, July 2026).
- Data map first: what is collected, why, legal basis, where stored, which processors (cloud, analytics, AI/LLM providers, WhatsApp/Meta), retention period.
- Notice (section 11, expanded): identity and contact of the database owner (and the privacy officer if appointed), what is collected, purpose, recipients. The PPA says the notice is only a minimum; valid consent depends on more (PPA consent paper, Feb 2026). Where consent is relied on, build a way to withdraw it.
- Especially-sensitive data (replaced "sensitive data"): check whether health, financial or similar data you hold is covered [VERIFY exact definition]. If so, add stricter security, minimisation, and check the 100,000-subject notification threshold.
- Privacy officer (DPO) is mandatory for certain categories of owners/processors [VERIFY whether the product's business falls in them].
- Registration of databases is narrowed, no longer the default [VERIFY].
- Build data-subject-request flows: access, correction, deletion, with a response process and log.
- Security per the Information Security Regulations; breach-response runbook; minimise PII in logs and AI prompts.
- Cookies/pixels: load analytics and ad pixels only after consent; separate consent switches.
- AI features: the PPA published draft guidance on AI (Apr 2025); disclose when a user talks to AI and when personal data goes to an external model provider.
- EU users: GDPR also applies, add a lawful basis, transfer mechanisms and DPA with processors.

## C. Cancellations, returns and subscriptions (Consumer Protection Law, distance sales)
- Distance sale (web/app/phone): cancellation within 14 days of receiving the goods or the transaction-details document, whichever is later. For services: 14 days from the agreement, and the cancellation must be at least two non-rest days before the service starts. Ongoing service (e.g. subscription): 14 days from the deal or written details, even if the service started.
- Cancellation fee: up to 5% of the price or NIS 100, whichever is lower. No fee, and full refund, if the product is defective or differs from what was promised. Refund within 14 days of notice.
- Extended window (4 months) for people 65+, people with disabilities and new immigrants when the deal included a phone call or chat.
- Any "no refunds" statement must be qualified to say it does not apply where the law grants cancellation.
- Digital content: the law has an exception for digital information/products, and a court rejected a refund for a digital course already used heavily. Draft a no-refund-after-access rule only if the statute explicitly allows it, disclose it before purchase, not only in the terms. [VERIFY exact section wording with a lawyer]
- Subscriptions (ongoing transactions): disclose renewal terms; no automatic renewal without clear explicit consent; remind the user before the end of a promotional period or renewal; allow cancellation at any time through the same channel used to sign up (including online notice); the subscription ends within 3 business days of notice. Class actions over auto-renewal (Photomyne, MyHeritage) show the risk.
- Product implications: a self-serve cancel button as easy as signup, pre-renewal email, receipts with transaction details, refund tooling that stores cancellation requests and timestamps.

## D. Marketing and messaging (Communications Law, section 30A, the spam law)
- Advertising by email, SMS, WhatsApp, messenger, fax or auto-dialer needs explicit prior consent. Recipients may claim up to NIS 1,000 per message with no proof of damage, and the advertiser bears the burden of proving consent.
- Exception in 30A(c) requires three cumulative conditions (details given in the course of a purchase or negotiation, a clear opt-out notice, clearly marketing content) [VERIFY wording].
- Use a separate, unticked marketing-consent field, never bundled into the Terms.
- Every message needs an easy unsubscribe; honor it immediately and store the opt-out. Sending after an opt-out risks "knowing" violation treatment.
- Service messages versus marketing: the boundary matters most for lead nurturing and warm-up sequences. Send these to legal review.
- WhatsApp Business: also follow Meta's policies (templates, 24-hour window), which are outside this statutory scope.

## Final checklist
- [ ] Clickwrap with versioned consent record
- [ ] Israeli governing law and courts in the terms
- [ ] Data map, notice, consent and withdrawal flows
- [ ] DPO / registration / sensitive-data questions resolved with a lawyer
- [ ] Data-subject-request process and breach runbook
- [ ] Cookie consent gates all pixels
- [ ] Cancellation policy matches the statute, with distance-sale and subscription flows
- [ ] Explicit renewal consent, pre-renewal reminder, easy cancel
- [ ] Separate marketing opt-in, unsubscribe, consent log
- [ ] Lawyer sign-off on all published documents

## Output
When asked to apply this skill, return: (1) the features touched, (2) required data fields and UI flows, (3) a gaps list with [VERIFY] items, (4) which policy documents must be updated. Do not state a legal conclusion as certain where the item is marked [VERIFY].