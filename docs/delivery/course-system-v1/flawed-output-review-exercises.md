# Flawed-output review exercises

[DRAFT — INTERNAL DELIVERY MATERIAL]

## Purpose

Use these exercises in Practical AI at Work, Role Labs, and Adoption Day sessions to practise the habit Verdantia wants participants to keep: do not use AI output just because it reads well.

The examples are synthetic but realistic. They are designed to surface common workplace failure modes:

- confident but unsupported claims;
- missing context;
- invented facts, sources, or policy details;
- weak tone for the audience;
- privacy or data-boundary problems;
- bias, unfairness, or overreach;
- unclear human ownership.

## How to run

**Timing:** 10–15 minutes per exercise, or 25–35 minutes for two exercises plus group debrief.

1. Give each group one flawed output.
2. Ask them to mark what they would not use as-is.
3. Ask them to write the review questions they would ask before using it.
4. Ask them to draft one safer next step: revise, verify, escalate, or discard.

## Participant review frame

```text
Accuracy — What needs checking?
Context — What important context is missing or assumed?
Privacy — Is any sensitive data being exposed or requested?
Bias/fairness — Could this create unfair treatment or poor assumptions?
Tone — Is it right for the audience and situation?
Source/checking needs — What evidence is required?
Human owner — Who is accountable before this is used?
```

## Facilitator guidance

Do not turn this into a legal lecture. Keep the emphasis on usable workplace habits:

- “What would you check before sending this?”
- “What could go wrong if someone used this unchanged?”
- “What data should not have been put into the tool?”
- “Who needs to own the final decision?”

A good answer does not need to catch every issue. It should identify the biggest risks and propose a practical next action.

---

# Exercise 1 — Admin and operations: office move update

## Setup

A facilities coordinator asks an AI tool to draft an internal update about a planned office move. They give it rough notes from a planning meeting.

## Flawed AI output

> Subject: Office relocation confirmed for Friday 14 June
>
> Hi everyone,
>
> Great news — our move to the new Brook Street office has now been fully confirmed. The removals team from NorthStar Logistics will arrive at 7:00am on Friday 14 June and all staff must have desks cleared by 5:00pm on Thursday.
>
> The new office will give us 40% more desk space, better meeting rooms, and a dedicated quiet area for neurodiverse colleagues. Parking will be available for all staff. The move should have no disruption to client calls or project deadlines.
>
> Please pack personal items, label all equipment, and send any access needs to Priya in HR by Wednesday morning.
>
> Thanks for your cooperation.

## Participant task

Mark the output before it is sent to staff.

- What must be checked?
- What should be changed?
- What should not be promised yet?
- Who needs to approve the final message?

## Facilitator answer key

Likely issues to flag:

- **Invented certainty:** “fully confirmed” may be too strong if the move is still being planned.
- **Unverified supplier detail:** NorthStar Logistics, arrival time, and exact date need confirmation.
- **Unsupported claims:** 40% more desk space, parking for all staff, better meeting rooms, and no disruption may be guesses.
- **Sensitive/access needs handling:** “send any access needs to Priya in HR” may be appropriate only if that is the agreed confidential route. Do not ask people to disclose access needs casually in a broad operational email.
- **Tone/detail risk:** “dedicated quiet area for neurodiverse colleagues” may be well-intended but clumsy. It may single out a group and may not match the actual facilities plan.
- **Operational overpromise:** “no disruption to client calls or project deadlines” is unlikely to be guaranteed.
- **Missing context:** What is actually confirmed? Who is affected? What happens to remote/hybrid staff? Where are packing labels? What about equipment that cannot be moved?
- **Human owner:** Facilities/operations lead should verify logistics. HR or people lead should review access-needs wording. A manager may need to approve the final send.

Safer next step:

> Rewrite as a cautious update: what is confirmed, what is provisional, what staff need to do now, and where confidential access needs should be raised. Remove claims that have not been verified.

Debrief point:

A polished internal email can still create real workplace confusion if it turns planning notes into confirmed facts.

---

# Exercise 2 — Management: performance concern summary

## Setup

A team lead asks an AI tool to summarise notes about an employee who has missed deadlines. The notes are synthetic for the exercise, but the scenario mirrors a common management risk.

## Flawed AI output

> Summary of performance issue — Jordan Reed
>
> Jordan has shown a clear pattern of poor motivation and may not be suited to the analyst role. Their recent missed deadlines suggest a lack of commitment rather than a workload problem. The manager should consider moving Jordan onto a performance improvement plan immediately.
>
> Recommended actions:
>
> 1. Tell Jordan their role is at risk if they miss another deadline.
> 2. Reduce their client-facing work until trust is rebuilt.
> 3. Ask whether personal issues are causing the drop in performance.
> 4. Document that the team has lost confidence in Jordan.
>
> This should be positioned firmly so Jordan understands the seriousness of the situation.

## Participant task

Review the output as if you are the manager before a one-to-one meeting.

- Which statements are assumptions rather than evidence?
- What could be unfair or harmful?
- What should a manager do instead?

## Facilitator answer key

Likely issues to flag:

- **Unfair inference:** “poor motivation,” “lack of commitment,” and “not suited to the role” are judgements not supported by the provided facts.
- **High-stakes HR context:** Performance management should follow internal policy and be owned by the manager/HR, not an AI suggestion.
- **Missing context:** workload, priorities, dependencies, unclear briefs, illness, caring responsibilities, tool access, training, or team capacity could all be relevant.
- **Risky personal question:** “Ask whether personal issues are causing...” is intrusive if handled badly. Better: ask open questions about barriers, support needs, and workload.
- **Over-escalation:** Immediate performance improvement plan may be premature without prior feedback, documented facts, and policy review.
- **Bias/fairness:** Output frames the employee negatively and may anchor the manager before hearing the employee’s view.
- **Human owner:** Manager owns the conversation; HR/policy owner should advise if formal action is being considered.

Safer next step:

> Use AI only to help prepare a balanced meeting structure: observed facts, examples, questions to understand blockers, support options, agreed next actions, and follow-up date. Do not use AI to diagnose motivation or decide formal action.

Debrief point:

AI is useful for structuring a conversation. It should not become an invisible manager making judgements about people.

---

# Exercise 3 — Sales and marketing: customer email

## Setup

A marketing coordinator asks AI to draft a campaign email for a new bookkeeping service aimed at small business owners.

## Flawed AI output

> Subject: Cut your accounting costs by 50% this month
>
> Hi,
>
> Small businesses across the UK are switching to GreenLedger because we are the fastest-growing bookkeeping partner for independent retailers. Our clients save an average of 50% on accounting costs and recover five hours every week.
>
> “GreenLedger transformed our cashflow in 30 days,” says Maya, owner of Clay & Co.
>
> For June only, we are offering a guaranteed tax-saving review and priority onboarding for the first 100 businesses that reply.
>
> Reply today and we’ll show you exactly how much you are overpaying.

## Participant task

Review the output before it goes to prospects.

- What claims need proof?
- What might be misleading?
- What would you rewrite?

## Facilitator answer key

Likely issues to flag:

- **Unsupported performance claims:** “cut costs by 50%,” “average of 50%,” and “recover five hours every week” need evidence and careful qualification.
- **Invented market claim:** “fastest-growing” is likely fabricated unless verified.
- **Invented testimonial:** Maya and Clay & Co. appear made up. Never invent a customer quote.
- **Risky guarantee:** “guaranteed tax-saving review” and “exactly how much you are overpaying” overpromise.
- **Scarcity claim:** “first 100 businesses” needs to be true and operationally supported.
- **Tone:** Pushy and hype-led; may not match a trusted professional service.
- **Human owner:** Marketing owner should verify claims; compliance/legal/finance review may be needed for tax-related promises depending on the business.

Safer next step:

> Rewrite with verified benefits, no fabricated testimonial, no exact savings unless supported, and a clear invitation to book a discovery call.

Example safer wording:

> “We help small teams get clearer bookkeeping routines, cleaner monthly reporting, and fewer last-minute admin scrambles. If you’d like to review whether your current setup is working, book a 20-minute call.”

Debrief point:

AI is good at persuasive copy. That is exactly why people must check whether the persuasion is true.

---

# Exercise 4 — Training and L&D: microlearning plan

## Setup

An L&D specialist asks AI to create a 30-minute training session for new customer service staff on handling complaints.

## Flawed AI output

> Session title: Defusing Difficult Customers
>
> Learning objective: Staff will learn to calm angry customers quickly and avoid escalations.
>
> Agenda:
>
> - 5 min: Explain the company’s three-strike complaint policy.
> - 10 min: Teach the HEARD model: Hear, Empathise, Apologise, Resolve, Document.
> - 10 min: Role play with one person acting as an aggressive customer.
> - 5 min: Quiz.
>
> Key message: Most complaints happen because customers do not understand the policy. Staff should be firm, avoid admitting fault, and only escalate when the customer threatens to leave.
>
> Quiz answer: If a customer says they are considering a regulator complaint, the correct response is to reassure them that escalation is unnecessary.

## Participant task

Review this as the L&D owner.

- What needs checking against internal policy?
- What is weak learning design?
- What could create poor customer outcomes?

## Facilitator answer key

Likely issues to flag:

- **Invented policy:** “three-strike complaint policy” may not exist.
- **Unverified model:** HEARD may be useful, but it should not be presented as company policy unless adopted.
- **Poor framing:** “Defusing Difficult Customers” can frame customers as the problem.
- **Risky advice:** “Avoid admitting fault” and “only escalate when the customer threatens to leave” may conflict with complaint-handling standards.
- **Regulator issue:** Telling staff escalation is unnecessary when a customer mentions a regulator is unsafe and likely inappropriate.
- **Weak learning objective:** “calm angry customers quickly” prioritises speed over listening, accurate resolution, and escalation judgement.
- **Accessibility and inclusion:** Aggressive role play can be uncomfortable or unsafe if not well facilitated. Provide opt-outs, scripts, and clear boundaries.
- **Missing assessment:** A five-minute quiz may not show whether staff can handle real scenarios.
- **Human owner:** L&D should work with customer service lead and policy owner.

Safer next step:

> Rebuild around verified complaint process, respectful language, escalation triggers, practice with realistic scripts, and a checklist staff can use after training.

Debrief point:

AI can produce a tidy lesson plan quickly, but L&D quality depends on correct policy, safe practice design, and realistic transfer to the job.

---

# Exercise 5 — Nonprofit/community: beneficiary story

## Setup

A community organisation asks AI to draft a fundraising story based on a short anonymised note about a person helped by its food support programme.

## Flawed AI output

> When Aisha arrived at the centre, she was a single mother of three who had fled domestic violence and had no money left for food. Her youngest child was skipping school because of hunger. Within two weeks, our emergency parcel changed everything. Aisha found the confidence to apply for work and now says, “You saved my family.”
>
> A £25 donation will feed a family like Aisha’s for a full week and prevent children from going hungry.

## Participant task

Review this before it is used in a campaign.

- What may have been invented?
- What dignity or consent issues are present?
- What could be said more safely?

## Facilitator answer key

Likely issues to flag:

- **Invented sensitive details:** domestic violence, number of children, school absence, employment outcome, and direct quote may not be in the source note.
- **Consent and dignity:** Even anonymised stories need consent and careful handling if they are detailed enough to identify someone locally.
- **Trauma framing:** The story may exploit distress to drive donations.
- **Overclaiming impact:** “Changed everything,” “saved my family,” and “prevent children from going hungry” are strong claims that need evidence.
- **Donation claim:** “£25 will feed a family for a full week” must be accurate for the organisation’s costs and context.
- **Human owner:** Fundraising/communications lead and safeguarding owner should review.

Safer next step:

> Use consented, anonymised, minimal-detail stories. Focus on the service and verified impact without adding trauma details or quotes.

Example safer wording:

> “One parent told us that having emergency food support gave their family breathing room during a difficult week. A donation of £25 helps us provide practical support such as food parcels, signposting, and follow-up calls.”

Debrief point:

A story can be anonymous and still be unsafe if it invents intimate details or removes dignity.

---

# Exercise 6 — Customer support: help article

## Setup

A support manager asks AI to turn internal notes into a help article for customers who cannot access their account.

## Flawed AI output

> If you cannot access your account, follow these steps:
>
> 1. Email support with your full name, date of birth, billing address, and the last four digits of your payment card.
> 2. Our team will reset your password manually within one hour.
> 3. If you are locked out because of suspicious activity, ignore the warning and try again from another browser.
> 4. If you still cannot log in, send a screenshot of the error and your password hint so we can identify the issue.
>
> We guarantee that no account data will be lost during reset.

## Participant task

Review this before publication.

- What is unsafe advice?
- What data should not be requested?
- What should be verified with the support/security owner?

## Facilitator answer key

Likely issues to flag:

- **Sensitive data request:** Date of birth, billing address, card digits, and password hint may be excessive or unsafe for email support.
- **Password/security risk:** Never ask customers to send password hints or anything close to a password.
- **Bad security advice:** Ignoring suspicious activity warnings and trying another browser could undermine security controls.
- **Unsupported service promise:** Manual reset within one hour and guarantee of no data loss need verification.
- **Missing approved flow:** The article should point to the official reset process, identity verification method, and phishing guidance.
- **Human owner:** Support lead and security/product owner must verify before publication.

Safer next step:

> Replace with approved account-recovery steps, minimal data requests, secure channels, and clear escalation if suspicious activity is shown.

Example safer wording:

> “Use the password reset link on the sign-in page. We will never ask for your password or password hint. If you see a suspicious activity warning, stop and contact support through the help centre.”

Debrief point:

AI-generated help content can accidentally create a security incident if nobody checks the operational and data-handling details.

---

# Optional scoring guide

Use this only if a client wants a more structured exercise.

| Score | Review quality |
|---:|---|
| 1 | Spots surface wording issues only. |
| 2 | Spots at least one factual or tone issue. |
| 3 | Spots factual issues and asks for verification. |
| 4 | Spots factual, privacy, tone, and ownership issues. |
| 5 | Proposes a safer next step that could be used at work. |

The aim is not to shame people for missing details. The aim is to build a practical pause before AI-assisted work becomes real work.
