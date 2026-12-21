---
name: ai-support-agent-setup
description: Set up an AI customer-support agent with a server service that can grow to more agents, on Claude or OpenAI.
---
# AI Support Agent

1. Ask: provider (Claude/OpenAI), channels, knowledge base, escalation policy.
2. An `agent-service` (Node/Python) on Railway: provider interface, agent registry, tools registry, memory (Redis/Postgres), queue.
3. First customer-support agent: system prompt, tools with minimal permissions, RAG (pgvector) with citations, escalation to a human.
4. Security: keys on the server, injection protection, human approval for sensitive actions, rate limit and token budget.
5. Evals: a golden question set + safety tests in CI. Logs with PII masking.
6. A "you are talking to an AI" notice and a link to a human. Document how to add a new agent.
