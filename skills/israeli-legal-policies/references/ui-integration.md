# UI Integration

The goal: make each legal duty visible and provable. Every pattern below has a "why", because the enforcement risk usually comes from the UI, not the text.

## 1. Legal pages and footer

- Routes: `/terms`, `/privacy`, `/cancellation` (Hebrew: `/he/…` or the default locale). Each page shows title, "last updated" date and version.
- Footer on every page: links to all three + **"ביטול עסקה"** link. For consumer sales, put a conspicuous cancellation link on the **home page** too (statutory duty, not just best practice).
- Keep versions immutable: store each published version (e.g., `legal_documents` table or versioned markdown files). Never edit a published version in place — publish a new one.
- RTL: Hebrew pages use `dir="rtl" lang="he"`.
- Accessibility: Israeli service-accessibility regulations require websites to meet IS 5568 (≈ WCAG 2.0 AA) and publish an accessibility statement (הצהרת נגישות). Legal pages and consent controls must be keyboard-accessible with proper labels.

## 2. Clickwrap at signup / checkout

Why: browsewrap ("by using this site…") is weak in Israeli courts; an active checkbox with prominent links and a server-side log is what proves assent.

```html
<label>
  <input type="checkbox" name="accept_terms" required>
  קראתי ואני מסכים/ה ל<a href="/terms" target="_blank">תקנון ותנאי השימוש</a>,
  ל<a href="/privacy" target="_blank">מדיניות הפרטיות</a>
  ול<a href="/cancellation" target="_blank">מדיניות הביטולים</a>
</label>

<label>
  <input type="checkbox" name="marketing_opt_in">
  אני מעוניין/ת לקבל עדכונים ודברי פרסומת בדוא"ל, SMS ו-WhatsApp (ניתן לבטל בכל עת)
</label>
```

Rules:
- Both boxes **unchecked by default**. Submit disabled until `accept_terms` is checked.
- Marketing consent is **separate and optional** — the service must work without it. Bundling marketing consent into the terms checkbox doesn't count as consent under §30A.
- Log on the server (not just client): `user_id`, `document`, `version`, `accepted_at` (UTC), `ip`, `user_agent`, `channel` (web/app/WhatsApp/phone), and the exact checkbox text shown.

Suggested schema:

```sql
CREATE TABLE consent_records (
  id            BIGSERIAL PRIMARY KEY,
  subject_id    TEXT NOT NULL,          -- user id, phone, or email
  consent_type  TEXT NOT NULL,          -- 'terms' | 'privacy' | 'cancellation' | 'marketing' | 'call_recording'
  doc_version   TEXT,                   -- e.g. 'terms-2026-10-v3'
  granted       BOOLEAN NOT NULL,       -- false = withdrawal
  channel       TEXT NOT NULL,          -- 'web' | 'app' | 'whatsapp' | 'phone'
  evidence      JSONB NOT NULL,         -- checkbox text, ip, user agent, message id, recording id
  created_at    TIMESTAMPTZ NOT NULL DEFAULT now()
);
```

Append-only: withdrawals are new rows, so you can prove the state at any date.

## 3. Pre-purchase disclosure (§14C(a)) and order document (§14C(b))

- On the checkout page, above the pay button: full price incl. VAT, delivery cost/date, renewal terms, cancellation summary + link, exclusions that apply to the items in the cart (e.g., "digital content — no cancellation once accessed").
- After payment, send an order confirmation (email and/or PDF) containing all §14C(a) details + transaction date + how to cancel. Store a copy — the cancellation window runs from its delivery.

## 4. Cancellation flow

- **Cancellation form** page (`/cancellation#form`): name, ID number (ת.ז.), order number, phone/email, reason (optional), checkbox "I'm a person with disability / senior citizen / new immigrant" (for the 4-month window).
- Accept cancellation by every statutory channel: the form, email, phone, registered mail, and the channel the deal was made in (e.g., WhatsApp).
- On submit: send an automatic acknowledgment with a reference number and date; compute refund = paid − min(5% × price, NIS 100) unless the reason is defect/breach; queue the refund for ≤ 14 days.
- **Subscriptions:** an in-account "Cancel subscription" button that works in the same number of steps as signup. No forced retention calls. Stop charging within 3 business days; pro-rate.
- **Fixed-term with renewal:** don't auto-renew without explicit prior consent; send a reminder before the term ends.

Refund helper:

```ts
export function cancellationFee(priceIls: number, reason: 'regret' | 'defect' | 'breach'): number {
  if (reason !== 'regret') return 0;
  return Math.min(priceIls * 0.05, 100);
}
```

## 5. Privacy notices at the point of collection

- Every form that collects personal data: a one-line notice + link next to the submit button (e.g., "המידע ישמש לטיפול בפנייתך. מסירתו אינה חובה, אך בלעדיו לא נוכל לחזור אליך. למדיניות הפרטיות").
- Cookie banner: essential cookies only until the user accepts; "Reject" as easy as "Accept".
- Data subject request form or email (access / correction / deletion / marketing removal) with tracking of response deadlines.

## 6. Conversational channels (WhatsApp, phone, chatbots)

- **First message / call greeting**: identify the business, state that an automated assistant is handling the conversation, that it's recorded/transcribed if so, and link to the privacy policy. Example: "שלום, הגעת ל[שם העסק]. השיחה מנוהלת ע"י עוזר אוטומטי ומוקלטת לצורך טיפול בפנייה. מדיניות פרטיות: [קישור]".
- **Marketing over WhatsApp/SMS**: only with documented opt-in; every promotional message starts with "פרסומת", includes sender name and contact, and an opt-out ("השב/י 'הסר' להסרה"). Process opt-outs immediately. Service messages (confirmations, reminders) don't need marketing consent but must not contain promotions.
- Log consent obtained in chat (message id + text) in `consent_records`.
- Respect the WhatsApp Business Policy separately (opt-in requirements of Meta).

## 7. Minors

If the service isn't for minors, add an age confirmation at signup. If it is, add parental consent and adjust the privacy notice language.
