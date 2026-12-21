---
name: "ai-chatbot-security-compliance"
description: "Secure LLM chatbots/AI agents using OWASP Top 10 for LLM Apps 2025, NIST AI 600-1 and EU AI Act Art. 50, while staying inside Israeli legal duties. Use for any chat agent, RAG, tool-calling or support bot; AI agent security, chatbots, prompt injection."
---

# AI Chatbot Security + Legal Compliance

Goal: every security control must also be legally safe. Security teams often add logging, filtering, monitoring and data sharing that themselves collect personal data or change what the user is told. So each control below carries its legal constraint. Also load `israeli-digital-product-compliance` for the statutory detail (privacy notice, consumer cancellation, spam law) and keep its [VERIFY] flags. This is a technical framework, not legal advice; have a lawyer approve before launch.

## Workflow
1. Map the agent: model/provider, tools and their permissions, data sources (RAG, DB, web), who can talk to it (anonymous, logged in, channel: web/WhatsApp), what it stores.
2. Walk the OWASP list below; record each risk as mitigated / accepted / open.
3. For each control, apply the legal constraint in the same row.
4. Run adversarial tests and the final checklist. Report gaps; never claim "secure".

Why layered: no single filter reliably stops prompt injection, because models do not separate trusted instructions from untrusted text. Design so a successful injection still cannot do damage.

## OWASP Top 10 for LLM Applications 2025 -> controls -> legal constraint

| ID | Risk | Security control | Legal constraint |
|---|---|---|---|
| LLM01 | Prompt injection (direct and indirect via documents, pages, emails) | Keep trusted instructions separate from untrusted content; define role/scope in system prompt; input and output filters; least privilege; human approval for sensitive actions; adversarial testing | Filtering/scanning conversations is processing of personal data: cover it in the privacy notice. Do not let the agent be talked into false promises (misleading-practices rule). |
| LLM02 | Sensitive information disclosure | Never put secrets or other users' data in the prompt/context; per-user data scoping enforced in code, not by the model; PII redaction in outputs and logs | Amendment 13: health/financial data may be "especially sensitive" [VERIFY]; minimise what enters prompts; breach runbook with notification duties. |
| LLM03 | Supply chain | Pin model/SDK versions, vet plugins/MCP servers/packages, scan dependencies, SBOM | Processors (LLM vendor, vector DB) need a data-processing agreement; list them as recipients in the privacy notice. |
| LLM04 | Data and model poisoning | Provenance and review of fine-tune/RAG data; no auto-ingest of user content into training or knowledge base | PPA draft AI guidance (Apr 2025) points to a separate explicit opt-in for using personal data to train; do not train on chats by default. |
| LLM05 | Improper output handling | Treat model output as untrusted: encode for HTML, parameterise queries, validate structured output against a schema before executing | Output must not strip legally required disclosures (cancellation rights, "no-refund" qualifiers). |
| LLM06 | Excessive agency | Minimum tools, minimum scopes, time-limited credentials, read-only by default, step limits, human approval for irreversible or money-moving actions | A refund/cancellation tool must make cancelling as easy as signing up. The agent must not block, delay or talk users out of a legal cancellation (dark-pattern risk). A chat with an agent can count as the "call" that extends the cancellation window for seniors, people with disabilities and new immigrants to 4 months. |
| LLM07 | System prompt leakage | Assume the prompt is public: no secrets, keys or authorization logic inside it; enforce permissions outside the model | Do not hide legally required disclosures in the prompt only; they must be visible in the UI. |
| LLM08 | Vector and embedding weaknesses | Per-tenant/per-user access control on retrieval; sanitize ingested documents; avoid mixing users' data in one index | Embeddings of personal data are still personal data: support deletion and data-subject requests across the vector store. |
| LLM09 | Misinformation / hallucination | Ground answers in approved sources with citation (RAG); refuse out-of-scope; confidence-based escalation to a human | Wrong statements about price, cancellation or legal rights can be misleading: restrict the agent to approved policy text. Health/legal/financial questions escalate. |
| LLM10 | Unbounded consumption | Rate limits, per-user token budgets, max context and tool steps, timeouts, spend alerts | Rate limiting identifiers (IP, device id) is personal data processing: disclose it, keep retention short. |

Note: OWASP has also published newer 2026 materials [VERIFY current edition] and an AI Agent Cheat Sheet; check genai.owasp.org before finalising.

## Legal overlay for chat agents
- **Disclose that the user talks to AI**: required for EU users by EU AI Act Article 50 (applies from 2 Aug 2026; fines up to EUR 15M or 3% turnover), and a good practice for Israel (PPA draft AI guidance direction). Show it in the UI, plus an easy hand-off to a human.
- **Privacy notice for chats**: what is collected, purpose, recipients (LLM provider), retention, how to delete. Consent where relied on must be withdrawable.
- **Logging/transcripts**: needed for security and evals, but limit retention, redact PII, restrict access, and do not reuse for training without separate consent.
- **Proactive messaging**: an agent that sends WhatsApp/SMS/email promotion needs prior explicit consent under section 30A (up to NIS 1,000 per message). Replies inside a user-initiated support chat are different from outbound marketing: send nurturing flows to legal review.
- **Consumer statements**: the agent speaks for the business. Use approved policy text for prices, refunds and renewals; log what it said.
- **Cross-border**: sending chats to a foreign LLM provider is a transfer of personal data: record the processor, region and DPA.
- **Children and sensitive topics**: add age-appropriate refusals and escalation rules where relevant.

## Testing and operations
- Red-team set: direct and indirect injection, system-prompt extraction, cross-user data requests, tool abuse, jailbreaks, runaway loops, cancellation-blocking. Run in CI; track pass rate.
- Evals for groundedness and refusal. Keep test data synthetic, never production chats.
- Monitoring: alerts on tool-call anomalies, spend spikes, refusals; log security events without raw PII.
- NIST AI 600-1 (Generative AI Profile, July 2024, voluntary) gives a governance vocabulary: map, measure, manage, govern. MITRE ATLAS is a useful adversary-technique catalogue [VERIFY before citing specifics].
- Incident runbook: contain (disable tool/agent, rotate keys), assess personal-data impact, notify as required, postmortem.

## Final checklist
- [ ] Agent map with tools, scopes, data sources
- [ ] Each OWASP LLM risk marked mitigated/accepted/open
- [ ] No secrets or other users' data in prompts; authorization enforced in code
- [ ] Human approval on irreversible/financial actions
- [ ] Output validated before render/execute
- [ ] AI disclosure + human hand-off in UI
- [ ] Privacy notice covers chat processing, processors, retention
- [ ] No training on chats without separate opt-in
- [ ] Cancellation/refund through agent is never obstructed
- [ ] Outbound messages follow 30A consent
- [ ] Red-team suite and incident runbook in place
- [ ] Lawyer sign-off on notices and agent statements

## Output
Return: (1) agent map, (2) OWASP risk table with status, (3) legal constraints applied, (4) gaps and [VERIFY] items, (5) tests to add.