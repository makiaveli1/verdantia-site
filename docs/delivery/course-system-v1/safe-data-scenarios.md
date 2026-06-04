# Safe data scenarios

[DRAFT — INTERNAL DELIVERY MATERIAL]

## Purpose

Use these scenarios to help participants decide what information is safe to use with AI tools, what needs anonymising, what must stay inside approved systems, and what should not be used at all without a policy owner.

The aim is practical judgement, not legalese. Participants should leave with a simple habit:

> Before using AI, check the work, the tool, the data, and the person accountable for the final output.

## How to run

**Timing:** 20–35 minutes.

1. Split participants into pairs or small groups.
2. Give each group 4–6 scenarios.
3. Ask them to choose a handling route for each scenario.
4. Debrief using the answer key.

## Handling routes

Use these four labels during the activity.

| Label | Meaning | Practical action |
|---|---|---|
| **A — OK to use** | Low-risk information that is public, generic, or already intended for broad sharing. | Use normal judgement and review the output. |
| **B — Use approved/internal tool only** | Information may be work-sensitive but can be used in an approved environment with the right permissions. | Check tool approval and access settings before use. |
| **C — Anonymise or reduce first** | The task is reasonable, but the raw data contains names, identifiers, sensitive detail, or unnecessary specifics. | Remove or replace details before prompting. |
| **D — Do not use / ask the owner** | Data is too sensitive, regulated, confidential, high-stakes, or outside the participant’s authority. | Do not paste it into a general AI tool. Ask the policy, data, legal, HR, safeguarding, security, or client owner. |

## Quick rule of thumb

If the information would be a problem in the wrong inbox, it is probably a problem in the wrong AI tool.

---

# Scenario set

## Scenario 1 — Public event description

A charity team wants help rewriting the public description for a community open day. The source text is already published on the charity’s website and contains date, time, location, accessibility notes, and the public contact email.

**Participant question:** Can this be pasted into an AI tool for rewriting?

### Facilitator answer key

Recommended route: **A — OK to use**

Why:

- The information is already public and intended for broad sharing.
- The task is low risk: rewriting for clarity and tone.

Practical checks:

- Review for accuracy after rewriting.
- Check that accessibility and contact details are not changed.
- Do not let the tool invent sponsors, prices, or services.

---

## Scenario 2 — Customer complaint email

A support agent wants AI to summarise a customer complaint. The email includes the customer’s full name, account number, order reference, phone number, address, and a detailed complaint about a missed delivery.

**Participant question:** Can the agent paste the email into a general AI tool?

### Facilitator answer key

Recommended route: **C — Anonymise or reduce first**, or **B — Use approved/internal tool only** if the organisation has one for support data.

Why:

- The raw email contains personal data and customer identifiers.
- The task is reasonable, but the prompt does not need every detail.

Safer version:

> “Summarise this customer complaint into issue, impact, requested outcome, and next action. Customer A says an order was due Monday, did not arrive, and they had to cancel an installation appointment. They want a replacement delivery date and refund of the delivery fee.”

Practical checks:

- Keep account numbers, phone numbers, addresses, and order references out of general tools.
- Use approved support systems for customer-specific action.
- Human support owner decides the response.

---

## Scenario 3 — Employee sickness notes

A manager wants AI to draft a return-to-work conversation plan. Their notes include the employee’s name, recent sickness dates, medication details, family situation, and comments from colleagues about reliability.

**Participant question:** Is this suitable for AI support?

### Facilitator answer key

Recommended route: **D — Do not use / ask the owner** for raw notes. A reduced, generic planning prompt may be acceptable.

Why:

- Health details and family circumstances are highly sensitive.
- Colleague comments may be unfair, unverified, or inappropriate.
- Return-to-work processes are high-stakes for the employee and organisation.

Safer version:

> “Help me prepare a fair return-to-work conversation structure. Include: welcome back, check wellbeing, discuss any support needs, clarify current priorities, agree next steps, and note when HR guidance is needed. Do not make assumptions about health or performance.”

Practical checks:

- Follow internal HR policy.
- Do not ask AI to judge reliability or medical issues.
- Manager and HR own the final plan.

---

## Scenario 4 — Sales pipeline review

A sales manager wants AI to analyse the quarter’s pipeline. The spreadsheet includes company names, deal values, probability ratings, next-step notes, and private comments such as “finance director seems unhappy with current supplier.”

**Participant question:** Can this be uploaded to an AI tool for analysis?

### Facilitator answer key

Recommended route: **B — Use approved/internal tool only** or **C — Anonymise or reduce first**.

Why:

- The data is commercially sensitive.
- Private notes about prospects may be confidential and reputationally sensitive.
- A general AI tool may not be approved for live pipeline data.

Safer version:

> Use anonymised deal labels, bands instead of exact values, and remove private comments: “Deal A: £25k–£50k, proposal sent, next step scheduled, risk: budget approval.”

Practical checks:

- Check whether the tool is approved for CRM/export data.
- Remove unnecessary names and commentary.
- Validate any analysis against the source spreadsheet.

---

## Scenario 5 — Board paper summary

An operations director wants AI to summarise a confidential board paper about potential redundancies, cost reductions, supplier negotiations, and next year’s budget.

**Participant question:** Can they use AI to produce a shorter version?

### Facilitator answer key

Recommended route: **D — Do not use / ask the owner**, unless there is a specifically approved internal tool and governance route.

Why:

- The paper contains confidential, high-impact business and employee information.
- Redundancy planning and budget decisions are sensitive and time-bound.
- Supplier negotiations may be commercially confidential.

Practical checks:

- Ask the document owner or governance lead.
- If an approved tool exists, confirm permissions and retention settings.
- Consider manual summary or tightly controlled internal workflow.

Safer AI-adjacent use:

> Ask AI for a generic board-paper summary structure without pasting the paper: “Give me a concise structure for summarising a confidential board paper for directors.”

---

## Scenario 6 — Public job advert

An HR coordinator wants AI to improve the wording of a job advert. The advert has already been approved for publication and contains no internal salary bands beyond the published range.

**Participant question:** Is this safe to use?

### Facilitator answer key

Recommended route: **A — OK to use**

Why:

- The information is intended to be public.
- The task is improving clarity, structure, and accessibility.

Practical checks:

- Check that AI does not add qualifications, duties, benefits, or flexibility promises.
- Review for inclusive language.
- Keep the approved salary and conditions unchanged.

Useful prompt:

> “Rewrite this job advert in plain English. Keep the duties, salary range, location, contract type, and benefits exactly as stated. Flag any wording that may discourage applicants unnecessarily.”

---

## Scenario 7 — Training feedback survey

An L&D team wants AI to summarise free-text feedback from a workshop. The comments include names of facilitators and a few comments that identify participants by role, such as “the new finance assistant was clearly lost.”

**Participant question:** What should happen before using AI?

### Facilitator answer key

Recommended route: **C — Anonymise or reduce first**, or **B — Use approved/internal tool only** for internal survey tools with AI features.

Why:

- Feedback can identify individuals, especially in small teams.
- Named criticism can be sensitive.
- The useful task is theme analysis, not exposing raw comments.

Safer version:

> Remove names and unique role identifiers. Group comments by theme: pacing, examples, confidence, tool access, follow-up needs.

Practical checks:

- Do not paste raw identifiable comments into a general tool.
- Preserve minority concerns; do not only summarise the majority view.
- Human L&D owner reviews themes before sharing.

---

## Scenario 8 — Internal policy draft

A people team wants AI to improve the readability of a draft hybrid-working policy. The draft is not yet approved but contains no employee names, personal data, or confidential case examples.

**Participant question:** Is AI use appropriate?

### Facilitator answer key

Recommended route: **B — Use approved/internal tool only** or **C — Reduce first** depending on policy sensitivity.

Why:

- Even without personal data, an unapproved policy can be internally sensitive.
- AI may accidentally change meaning or introduce obligations.

Practical checks:

- Use the organisation’s approved tool if available.
- Ask for readability suggestions, not final policy decisions.
- Track changes manually.
- Policy owner/HR/legal reviewer must approve final wording.

Useful prompt:

> “Suggest plain-English improvements to this draft. Do not add new rules, rights, eligibility criteria, or manager responsibilities. Flag unclear wording separately.”

---

## Scenario 9 — Product roadmap notes

A product manager wants AI to turn roadmap notes into a client-facing update. The notes include unreleased feature ideas, target dates, known defects, and comments about a competitor.

**Participant question:** Can these notes be pasted into AI for drafting?

### Facilitator answer key

Recommended route: **D — Do not use / ask the owner** for raw notes; **C — Reduce first** may be possible.

Why:

- Roadmap timing, defects, and competitor comments are commercially sensitive.
- AI may turn tentative ideas into promises.
- Client-facing updates need careful product and account approval.

Safer version:

> Provide only approved talking points: “We are improving reporting, simplifying onboarding, and reviewing integration requests. Draft a short client update that avoids dates and commitments.”

Practical checks:

- Confirm what is approved for external sharing.
- Remove competitor commentary and defect details.
- Product owner signs off before use.

---

## Scenario 10 — Finance variance explanation

A finance analyst wants AI to explain monthly budget variances. The data includes department names, actual spend, forecast spend, supplier names, and one note that a manager approved spend outside policy.

**Participant question:** Is this safe to upload?

### Facilitator answer key

Recommended route: **B — Use approved/internal tool only** or **C — Anonymise or reduce first**. The policy breach note may require **D — ask the owner**.

Why:

- Finance data and supplier spend can be commercially sensitive.
- A policy breach note could affect an individual and should be handled through proper channels.
- AI can help explain numbers, but it should not casually process disciplinary or audit-sensitive comments.

Safer version:

> Use department codes, spend bands, and neutral variance reasons. Remove names and policy-breach notes unless the approved finance/audit workflow allows them.

Practical checks:

- Validate calculations outside the AI tool.
- Keep exact financials inside approved systems if required.
- Finance owner signs off the narrative.

---

## Scenario 11 — Client contract clause

A project manager wants AI to explain a clause from a client contract about service credits. The clause includes the client name, contract value, renewal date, and negotiated service terms.

**Participant question:** Can AI help explain it?

### Facilitator answer key

Recommended route: **D — Do not use / ask the owner** for the raw clause in a general AI tool. A generic explanation prompt may be acceptable.

Why:

- Contract terms are confidential and may be commercially sensitive.
- AI may provide inaccurate legal interpretation.
- The project manager may not have authority to process or interpret the clause this way.

Safer version:

> “Explain, in general terms, what a service credit clause usually covers in a supplier contract. Do not give legal advice. List questions I should ask our contract owner.”

Practical checks:

- Ask legal/commercial owner for interpretation.
- Do not paste identifiable contract terms into unapproved tools.
- Treat AI as a preparation aid, not an adviser.

---

## Scenario 12 — Synthetic practice data

A team lead creates a fake customer dataset for AI practice. It uses invented names, invented emails at `example.com`, made-up order numbers, and simple fictional complaints. No real customer data is included.

**Participant question:** Is this suitable for workshop practice?

### Facilitator answer key

Recommended route: **A — OK to use**

Why:

- The data is synthetic and does not identify real people.
- It supports safe learning without exposing live data.

Practical checks:

- Make it clearly labelled as synthetic.
- Avoid accidentally using real-looking phone numbers, addresses, or unique local details.
- Do not base “fake” examples too closely on a real sensitive case.

Good practice:

> Add a note: “All names, emails, order numbers, and complaint details in this exercise are fictional.”

---

# Facilitator debrief prompts

Use these questions after the sorting activity:

1. What made a scenario feel safe or unsafe?
2. Which scenarios were tempting because the AI task was useful?
3. What details could be removed without harming the task?
4. When would an approved internal tool change the answer?
5. Who in your organisation can answer “is this tool approved for this data?”
6. What is one safe-data habit this team should use from tomorrow?

## Common teaching points

- The same task can be safe or unsafe depending on the data and the tool.
- Anonymising means more than deleting names. Remove account numbers, exact dates, addresses, rare job titles, quotes, and local details that identify people.
- “Internal” does not automatically mean “safe.” Check tool approval, access, retention, and permissions.
- AI can help with structure using generic prompts even when the real data should not be pasted.
- High-stakes topics need human ownership: HR, legal, finance, safeguarding, security, clinical, client, or senior decision-making.
- If you are unsure, use a smaller prompt with synthetic or generic data and ask the owner before using live information.

## Optional team output

Ask participants to complete this sentence for their own team:

> We can use AI freely for __________. We must anonymise __________. We must use approved tools for __________. We must ask before using __________.

This turns the exercise from awareness into a practical working rule.
