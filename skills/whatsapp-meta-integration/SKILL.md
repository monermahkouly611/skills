---
name: whatsapp-meta-integration
description: Connect an official WhatsApp agent through the Meta Cloud API - service, leads, warm-up, attribution.
---
# WhatsApp via Meta

Needed from the user: a verified Meta Business Manager, a number, a Meta app, permissions. Don't invent keys.
1. Set up the WhatsApp Cloud API: access token (system user), phone number id, webhook verify token. All in Secrets.
2. Webhook endpoint: signature verification, fast ack, Redis queue, idempotency.
3. Connect to `agent-service` (`ai-support-agent-setup`) + escalation to a human.
4. Lead model: `lead(id, phone, name, source, group, campaign, status, score, consent, timestamps)`; attribution by UTM/click-to-WhatsApp/QR.
5. Templates: for warm-up and for messages outside the 24-hour window; submit for Meta approval. Nurture sequences with frequency limits and opt-out.
6. Tests in the sandbox. Monitor deliveries and errors.
7. Comply with Meta policy and Israeli spam law section 30A (opt-in).
