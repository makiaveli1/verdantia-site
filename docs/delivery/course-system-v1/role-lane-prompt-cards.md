# Role-lane prompt cards — Practical AI at Work

[DRAFT — INTERNAL DELIVERY MATERIAL]

## Purpose

Participant-facing prompt cards for the Verdantia flagship workshop and role labs. Each card gives a safe starting prompt for a common workplace task, plus review checks and adaptation notes.

Use these during:

- role-lane practice;
- prompt rewriting exercises;
- role labs;
- post-workshop follow-up packs.

The cards are designed to teach judgement, not to create a “magic prompt” library.

## Universal rules before using any card

1. **Use approved tools.** If the task involves internal, customer, employee, financial, legal, medical, or confidential information, use only tools approved for that data.
2. **Use synthetic or anonymised examples in training.** Do not paste live client-sensitive material into public tools.
3. **Keep the human owner visible.** AI can draft, sort, and suggest. A person still decides, verifies, and sends.
4. **Ask for uncertainty.** Prompts should make the tool identify assumptions, gaps, and what needs checking.
5. **Review before use.** Check accuracy, privacy, tone, bias/fairness, sources, and policy fit.

## The Verdantia prompt frame

```text
Role → Task → Context → Constraints → Output format → Review criteria
```

Quick fill-in:

```text
You are helping [role/person].

Task: [what you want done]

Context: [audience, situation, purpose, key facts]

Constraints:
- [data boundary]
- [tone]
- [what not to do]
- [policy/tool limits]

Output format:
- [table / email / checklist / brief / outline]

Review criteria:
- Flag assumptions.
- List what a human must verify.
- Do not invent facts.
```

## How to run role-lane practice

1. Pick one card from the lane closest to your work.
2. Replace bracketed text with safe synthetic or approved material.
3. Run the prompt or compare it to the offline sample output.
4. Mark what must be reviewed before use.
5. Convert the useful parts into a repeatable workflow step.

---

# Lane 1 — Admin and operations

Common safe first uses:

- summarising meeting notes;
- drafting process checklists;
- rewriting internal updates;
- preparing handover notes;
- sorting tasks into owners, deadlines, and dependencies.

Avoid using unapproved tools for:

- employee records;
- personal data;
- private finance information;
- confidential supplier terms;
- live client documents.

## Card A1 — Meeting notes to action log

### Use when

You have rough notes and need a structured follow-up.

### Prompt

```text
You are helping an operations coordinator turn rough meeting notes into a practical follow-up.

Task: Convert the notes into:
1. a concise summary;
2. an action log with owner, action, deadline/status, and dependency;
3. open questions;
4. a short draft update for [audience].

Context:
- Meeting topic: [topic]
- Audience for update: [project group / team / sponsor]
- Anything not yet confirmed: [list]

Constraints:
- Use only the notes provided.
- Do not invent decisions, owners, dates, or approvals.
- Mark missing information as "Needs confirmation".
- Keep the tone [calm/practical/formal/friendly].
- Do not include sensitive personal or client information.

Output format:
- Summary
- Action log table
- Open questions
- Draft update

Review criteria:
- Separate confirmed decisions from assumptions.
- Flag risks and dependencies.
- List what a human must verify before sending.

Notes:
[Paste safe notes]
```

### Human review checks

- Are owners and deadlines real, or guessed?
- Has the tool turned a possibility into a decision?
- Is the audience right?
- Is any sensitive information included?
- Does the update need approval before sending?

### Make it stronger by adding

- a project name;
- decision status;
- preferred update length;
- who is allowed to receive the update;
- any terms the organisation uses for priorities or risks.

## Card A2 — Process checklist from messy steps

### Use when

A process lives in someone’s head and needs a first documented version.

### Prompt

```text
You are helping document a repeatable internal process.

Task: Turn the rough steps below into a clear process checklist for [role/team].

Context:
- Process: [name]
- Who uses it: [role/team]
- When it starts: [trigger]
- Desired outcome: [outcome]

Constraints:
- Do not add policy requirements unless they are in the notes.
- Mark unclear steps as "Needs confirmation".
- Keep the checklist practical and short enough to use during work.
- Include handoff points and common failure points.

Output format:
1. Process purpose
2. Trigger and end point
3. Step-by-step checklist
4. Roles/owners table
5. Common risks or missing information
6. Questions to ask the process owner

Review criteria:
- Does each step have an owner or clear role?
- Are any assumptions visible?
- What must be checked with the process owner?

Rough steps:
[Paste safe synthetic or approved notes]
```

### Human review checks

- Does the process match how work really happens?
- Are approvals accurate?
- Are exceptions handled?
- Is anything confidential included unnecessarily?

## Card A3 — Rewrite an internal update

### Use when

A message is too long, unclear, or likely to create confusion.

### Prompt

```text
You are helping rewrite an internal update for clarity.

Task: Rewrite the draft message below so it is clear, concise, and appropriate for [audience].

Context:
- Audience: [team/project group/all staff]
- Purpose: [inform / request action / explain change]
- Required action from readers: [action]
- Deadline: [deadline or "none"]

Constraints:
- Do not change the meaning.
- Do not add new facts.
- Keep the tone [plain/calm/friendly/direct].
- Make any requested action obvious.
- If the original contains ambiguity, list questions instead of guessing.

Output format:
- Improved subject line
- Rewritten message
- Bullet list of what changed
- Questions/risks to check before sending

Draft:
[Paste safe draft]
```

### Human review checks

- Did the tool preserve the meaning?
- Did it make the deadline/action clear?
- Is the tone right for the organisation?
- Does someone need to approve the message?

## Card A4 — Handover note builder

### Use when

Someone is going on leave or handing over recurring work.

### Prompt

```text
You are helping prepare a practical handover note.

Task: Create a handover note for [role/task/project] using the information below.

Context:
- Handover period: [dates]
- Person taking over: [role/name if appropriate]
- Work covered: [tasks/projects]
- Important deadlines: [dates]

Constraints:
- Do not include passwords, private personal data, or confidential information.
- Mark unknowns as "Needs confirmation".
- Separate urgent items from background information.
- Include where approved documents can be found, but do not paste restricted content.

Output format:
1. Overview
2. Urgent items
3. Recurring tasks
4. Key contacts/roles
5. Documents or systems to check
6. Risks and open questions

Handover notes:
[Paste safe notes]
```

### Human review checks

- Are access details handled safely?
- Are deadlines accurate?
- Are responsibilities clear?
- Is the handover too dependent on one person’s memory?

---

# Lane 2 — Managers and team leads

Common safe first uses:

- preparing decision briefs;
- structuring meeting agendas;
- identifying risks and assumptions;
- drafting internal updates;
- preparing coaching conversations without outsourcing judgement.

Avoid using unapproved tools for:

- performance management records;
- disciplinary issues;
- grievance or wellbeing details;
- personal employee data;
- decisions that require human accountability.

## Card M1 — Decision brief from options

### Use when

You need to compare options before a meeting or sponsor decision.

### Prompt

```text
You are helping a manager prepare a decision brief. You are not making the final decision.

Task: Compare the options below and create a concise decision brief.

Context:
- Decision question: [question]
- Audience: [manager / sponsor / team]
- Goal: [what the decision should improve]
- Constraints: [budget/time/policy/data/resource constraints]

Options:
[Option A]
[Option B]
[Option C]

Constraints:
- Use only the information provided.
- Do not invent data, costs, legal advice, or stakeholder views.
- Make assumptions visible.
- Include what to verify before deciding.
- Recommend a safe first test if appropriate.

Output format:
1. Decision question
2. Option comparison table: benefits, risks, effort, controls
3. Assumptions and unknowns
4. Recommended next step or test
5. Questions for the decision owner

Review criteria:
- Is the recommendation proportionate?
- Are risks and data boundaries clear?
- What needs human judgement?
```

### Human review checks

- Is any option unfairly framed?
- Are costs, benefits, or risks invented?
- Are affected people represented accurately?
- Is the next step reversible?

## Card M2 — Meeting agenda for a useful decision

### Use when

A meeting risks becoming a discussion with no decision.

### Prompt

```text
You are helping a manager design a meeting agenda that leads to a clear outcome.

Task: Create a focused agenda for [meeting topic].

Context:
- Meeting length: [minutes]
- Participants: [roles]
- Desired outcome: [decision / input / alignment / next actions]
- Background: [brief facts]
- Decisions already made: [if any]
- Decisions not yet made: [if any]

Constraints:
- Keep discussion time realistic.
- Include pre-reading only if necessary.
- Do not invent decisions or stakeholder positions.
- Include a final action/owner check.

Output format:
- Meeting purpose
- Pre-work, if any
- Timed agenda
- Decision points
- Questions to answer
- Follow-up action template

Review criteria:
- Does the agenda fit the time?
- Is the decision owner clear?
- Are participants asked for the right type of input?
```

### Human review checks

- Are the right people in the room?
- Does this need a meeting at all?
- Is there enough information to decide?
- Are next actions likely to be captured?

## Card M3 — Risk and assumption scan

### Use when

A plan sounds plausible but needs stress-testing.

### Prompt

```text
You are helping a team lead review a draft plan for risks and assumptions.

Task: Scan the plan below and identify risks, assumptions, missing information, and review points.

Context:
- Plan purpose: [purpose]
- Team affected: [team]
- Timeframe: [timeframe]
- Non-negotiables: [constraints]

Constraints:
- Do not rewrite the whole plan unless asked.
- Do not invent facts.
- Be constructive and specific.
- Separate high-risk issues from minor improvements.

Output format:
1. Top risks table: risk, why it matters, suggested control
2. Assumptions to verify
3. Missing information
4. Questions for the plan owner
5. Safe first test or pilot idea

Plan:
[Paste safe plan]
```

### Human review checks

- Are risks realistic or speculative?
- Are controls practical?
- Does the tool miss people/change-management issues?
- Does this need expert review?

## Card M4 — Prepare for a coaching conversation

### Use when

You want to organise your thoughts before a low-stakes coaching conversation.

### Prompt

```text
You are helping a manager prepare for a supportive coaching conversation. This is not a disciplinary, HR, medical, or legal matter.

Task: Help structure a respectful conversation about [work behaviour/output], focused on support and next steps.

Context:
- Situation: [specific work situation, anonymised if training]
- Desired outcome: [clarity/support/improvement]
- What is known: [facts]
- What is not known: [unknowns]

Constraints:
- Do not diagnose motives, personality, health, or intent.
- Do not write formal HR/performance language.
- Keep the tone respectful and specific.
- Include questions the manager can ask rather than assumptions.
- Mark anything that should be referred to HR/policy.

Output format:
- Preparation notes
- Conversation structure
- Open questions
- Phrases to avoid
- Follow-up actions
- Escalation/policy cautions
```

### Human review checks

- Is this truly a coaching conversation, or does it need HR guidance?
- Are examples specific and work-related?
- Does the prompt avoid personal or sensitive details?
- Is the manager retaining responsibility?

---

# Lane 3 — Sales and marketing

Common safe first uses:

- generating message options;
- checking claims;
- adapting tone by channel;
- summarising public research;
- planning campaign tasks.

Avoid using unapproved tools for:

- confidential pipeline data;
- private customer notes;
- unreleased pricing or strategy;
- unsupported performance claims;
- personal data from prospects or customers.

## Card S1 — Message options without overclaiming

### Use when

You need several positioning routes for an offer, event, or campaign.

### Prompt

```text
You are helping draft credible marketing message options.

Task: Create message options for [offer/campaign/event].

Context:
- Audience: [audience]
- Problem they recognise: [problem]
- Offer/promise: [plain description]
- Tone: [tone]
- Channel: [LinkedIn/email/web/event listing]
- Proof available: [none / testimonials / public case study / internal data approved for use]

Constraints:
- Do not invent proof, statistics, case studies, guarantees, awards, or named clients.
- Avoid hype and exaggerated transformation claims.
- Keep claims supportable from the context.
- Make unsupported claims visible.

Output format:
1. Three positioning angles with when to use each
2. Draft copy for [channel] under [word count]
3. Claim-check table: phrase, support status, suggested edit
4. Questions before publishing

Offer details:
[Paste safe details]
```

### Human review checks

- Does every claim have support?
- Is the tone credible for the brand?
- Are there regulated claims or legal review needs?
- Is the call to action appropriate?

## Card S2 — Turn public research into a buyer snapshot

### Use when

You are preparing for a market, segment, or account conversation using public information.

### Prompt

```text
You are helping summarise public research into a buyer snapshot. Treat this as preparation, not a source of truth.

Task: Summarise the information below into a practical snapshot for [audience/team].

Context:
- Source type: [website copy / public report / public posts / notes from approved research]
- Buyer segment/account: [name or synthetic label]
- Purpose: [meeting prep / campaign planning / message testing]

Constraints:
- Use only the provided material.
- Do not infer private strategy, budget, intent, or pain points as facts.
- Separate observations from hypotheses.
- Include source-checking needs.

Output format:
1. Plain-English summary
2. Observable themes
3. Possible needs or hypotheses, clearly labelled
4. Message angles to test
5. What to verify with a human/source

Material:
[Paste public or approved material]
```

### Human review checks

- Are hypotheses labelled as hypotheses?
- Is any private information being inferred too strongly?
- Are sources current and credible?
- Would this feel respectful if the buyer saw it?

## Card S3 — Campaign task plan

### Use when

You have a campaign idea and need the work broken into steps.

### Prompt

```text
You are helping a marketing coordinator turn a campaign idea into a practical task plan.

Task: Create a task plan for [campaign].

Context:
- Campaign goal: [goal]
- Audience: [audience]
- Channels: [channels]
- Launch date or window: [date]
- Assets available: [assets]
- Constraints: [budget/tools/approval]

Constraints:
- Do not invent budget, performance forecasts, or approvals.
- Include review/approval points.
- Keep the plan realistic for [team size].
- Include risks and dependencies.

Output format:
- Campaign summary
- Workstream table: task, owner role, due date/status, dependency
- Approval checklist
- Risks and mitigations
- First three actions
```

### Human review checks

- Are timelines realistic?
- Are approval owners real?
- Does the plan rely on assets that do not exist?
- Are measurement assumptions clear?

## Card S4 — Review copy for clarity and risk

### Use when

You have draft copy and want a structured review before publishing.

### Prompt

```text
You are reviewing draft copy for clarity, credibility, and risk. Do not rewrite it yet unless asked.

Task: Review the copy below and flag issues.

Context:
- Audience: [audience]
- Channel: [channel]
- Desired action: [action]
- Claims that are approved: [list]
- Claims that are not approved: [list or "unknown"]

Constraints:
- Do not invent evidence.
- Flag unsupported claims.
- Flag vague, hype-led, or confusing language.
- Flag possible compliance/brand review needs.

Output format:
1. Overall clarity note
2. Issue table: phrase, issue, risk, suggested edit
3. Claims needing evidence
4. Questions before publishing

Copy:
[Paste draft]
```

### Human review checks

- Is the review too conservative or too permissive?
- What must legal/brand/product approve?
- Does the edit still sound human?
- Does it preserve the strategic intent?

---

# Lane 4 — Training and L&D

Common safe first uses:

- drafting session outlines;
- creating quiz questions;
- adapting explanations for learner levels;
- drafting feedback comments;
- producing facilitator checklists.

Avoid using unapproved tools for:

- learner personal data;
- assessment results tied to named people;
- confidential internal capability reviews;
- sensitive HR or performance information.

## Card L1 — Session outline from a learning goal

### Use when

You need a first draft structure for a workshop, webinar, or module.

### Prompt

```text
You are supporting an L&D designer. Create a draft session outline for human review.

Task: Design a [length] session on [topic].

Context:
- Audience: [audience]
- Delivery mode: [live online / in-person / self-paced]
- Learning goal: [goal]
- Existing knowledge level: [beginner/intermediate/advanced/mixed]
- Must include: [activities/elements]

Constraints:
- Keep language accessible.
- Do not include legal, HR, medical, or policy advice unless provided.
- Avoid sensitive or high-stakes scenarios unless approved.
- Include timings and facilitator prompts.
- Mark assumptions.

Output format:
1. Session overview
2. Learning outcomes
3. Timed agenda
4. Activity instructions
5. Materials needed
6. Risks/accessibility considerations
7. Review questions for the L&D owner
```

### Human review checks

- Does the outline meet the learning goal?
- Are timings realistic?
- Are activities safe for the audience?
- Does it need accessibility adjustments?

## Card L2 — Quiz questions with rationales

### Use when

You need a first draft knowledge check.

### Prompt

```text
You are helping create a low-stakes knowledge check.

Task: Write [number] quiz questions for [topic] and [audience].

Context:
- Learning outcomes: [outcomes]
- Level: [beginner/intermediate]
- Question types allowed: [multiple choice / true-false / scenario]
- Content source: [paste approved content]

Constraints:
- Test understanding, not trick memory.
- Include correct answers and rationales.
- Do not introduce facts not in the source content.
- Avoid ambiguous questions.
- Flag questions that need subject-matter review.

Output format:
- Question table: question, options, correct answer, rationale, outcome tested
- Review notes for SME/L&D owner

Source content:
[Paste approved content]
```

### Human review checks

- Does each question map to an outcome?
- Is there one clearly correct answer?
- Are rationales accurate?
- Are questions accessible and bias-aware?

## Card L3 — Adapt explanation for learner level

### Use when

Material is too technical, too basic, or not suitable for the audience.

### Prompt

```text
You are helping adapt learning material for a specific audience.

Task: Rewrite the explanation below for [learner level/audience].

Context:
- Audience: [audience]
- Prior knowledge: [level]
- Purpose: [what learners need to do after reading]
- Tone: [plain/supportive/professional]

Constraints:
- Preserve the core meaning.
- Do not add new policy or technical claims.
- Define necessary terms simply.
- Include one safe example if helpful.
- List anything that needs subject-matter review.

Output format:
- Rewritten explanation
- Terms simplified
- Example, if useful
- What changed
- Review questions

Original material:
[Paste approved material]
```

### Human review checks

- Is the explanation accurate after simplification?
- Does it patronise or overcomplicate?
- Are examples safe and relevant?
- Does SME review need to happen?

## Card L4 — Draft learner feedback comments

### Use when

You need wording support for constructive, low-stakes feedback.

### Prompt

```text
You are helping draft constructive learning feedback. This is not a formal HR or performance-management document.

Task: Draft feedback comments for a learner based on the work evidence below.

Context:
- Learning activity: [activity]
- Criteria: [criteria]
- Tone: [supportive/specific/practical]
- Feedback purpose: [development / next practice step]

Constraints:
- Do not infer personality, motivation, health, or private circumstances.
- Do not include sensitive personal data.
- Be specific about the work evidence.
- Include one strength and one next step.
- Mark anything the assessor must verify.

Output format:
- Feedback comment
- Evidence referenced
- Suggested next step
- Assessor review notes

Evidence:
[Paste anonymised or approved evidence]
```

### Human review checks

- Is the feedback evidence-based?
- Is the tone fair and useful?
- Are there any personal inferences?
- Does the assessor agree with the judgement?

---

# Lane 5 — Nonprofit and community teams

Common safe first uses:

- volunteer updates;
- event planning;
- funding first drafts;
- impact-note structuring;
- community communications.

Avoid using unapproved tools for:

- beneficiary personal stories without permission;
- safeguarding details;
- health, immigration, housing, or financial hardship information;
- donor private data;
- invented impact numbers.

## Card N1 — Volunteer update

### Use when

You need a clear, warm update for volunteers.

### Prompt

```text
You are helping a community coordinator draft a volunteer update.

Task: Turn the notes below into a clear volunteer update.

Context:
- Audience: [volunteers/group]
- Purpose: [inform/request help/confirm plan]
- Tone: warm, practical, respectful
- Action needed: [action]
- Deadline: [deadline]

Constraints:
- Do not include private beneficiary, volunteer, or safeguarding information.
- Do not invent confirmed dates, roles, or approvals.
- Make the action needed clear.
- Keep it short enough to read quickly.

Output format:
- Subject/title
- Draft message
- Action checklist
- What needs verifying before sending

Notes:
[Paste safe notes]
```

### Human review checks

- Are any personal or safeguarding details included?
- Is the ask clear?
- Are dates/venues confirmed?
- Does the message respect volunteer time?

## Card N2 — Funding note without invented proof

### Use when

You need a first draft for a small grant, funder email, or project summary.

### Prompt

```text
You are helping draft a funder-facing note for a community project.

Task: Write a short funding note based only on the information provided.

Context:
- Organisation/project: [name]
- Funding requested: [amount]
- Purpose of funding: [purpose]
- Community need: [need]
- Confirmed evidence/proof: [list, or "none yet"]
- Tone: clear, practical, community-centred

Constraints:
- Do not invent impact statistics, quotes, beneficiary stories, partnerships, permissions, or previous results.
- Do not imply provisional plans are confirmed.
- Mark gaps a human must fill.
- Avoid emotionally exploitative language.

Output format:
1. Draft note under [word count]
2. Claim-check table
3. Missing information
4. Questions before submission

Project notes:
[Paste safe notes]
```

### Human review checks

- Are all impact claims supported?
- Is permission needed for any story or quote?
- Does the funder require a specific format?
- Are costs accurate?

## Card N3 — Community event checklist

### Use when

You need to organise an event plan from scattered notes.

### Prompt

```text
You are helping a community team create a practical event checklist.

Task: Turn the event details below into a planning checklist and volunteer rota structure.

Context:
- Event: [event]
- Audience: [audience]
- Date/time: [confirmed or provisional]
- Venue: [confirmed or provisional]
- Known activities: [activities]
- Required approvals: [safeguarding/venue/insurance/etc.]

Constraints:
- Mark provisional details clearly.
- Do not invent attendance numbers, approvals, partners, or permissions.
- Include safeguarding and accessibility review points if relevant.
- Avoid collecting unnecessary personal data.

Output format:
- Checklist by phase
- Volunteer role table
- Risk/approval list
- Items to verify
- Short participant-facing description

Event notes:
[Paste safe notes]
```

### Human review checks

- Are approvals real and complete?
- Is the plan safe and accessible?
- Are roles realistic for volunteer capacity?
- Is any participant data collection necessary and approved?

## Card N4 — Impact notes into a short report structure

### Use when

You have scattered activity notes and need a report outline, not invented impact.

### Prompt

```text
You are helping structure a short community impact report from approved notes.

Task: Organise the notes below into a report outline.

Context:
- Reporting period: [period]
- Audience: [trustees/funder/community]
- Activities included: [activities]
- Approved evidence: [counts/quotes/stories with permission]

Constraints:
- Do not invent numbers, quotes, outcomes, or causal claims.
- Distinguish activities from outcomes.
- Mark evidence gaps.
- Avoid including personal or sensitive beneficiary details.

Output format:
1. Executive summary draft
2. Activity summary
3. Evidence table: claim, support, gap
4. Human stories section placeholder, if permission exists
5. Questions before publication

Notes:
[Paste approved notes]
```

### Human review checks

- Are activities being overstated as outcomes?
- Is permission documented for quotes/stories?
- Are numbers accurate and sourced?
- Is the report respectful to the community?

---

# Lane 6 — Customer support

Common safe first uses:

- summarising support themes;
- drafting help-centre outlines;
- rewriting technical explanations plainly;
- preparing escalation checklists;
- classifying synthetic or anonymised ticket examples.

Avoid using unapproved tools for:

- live customer tickets with personal data;
- account identifiers;
- confidential product incidents;
- security details;
- promises outside support policy.

## Card C1 — Support themes from ticket snippets

### Use when

You want to understand recurring customer questions from safe, anonymised snippets.

### Prompt

```text
You are helping a customer support team summarise themes from anonymised support snippets.

Task: Identify recurring themes, likely article needs, and review questions.

Context:
- Product/service: [product]
- Time period: [period]
- Snippets are [synthetic/anonymised/approved]
- Known product facts: [facts]

Constraints:
- Do not include customer names, account details, ticket IDs, or personal data.
- Do not invent product behaviour.
- Separate confirmed facts from questions for product review.
- Keep recommendations practical.

Output format:
1. Theme summary
2. Theme table: theme, evidence snippet numbers, likely cause, suggested action
3. Help-centre article ideas
4. Product/support questions
5. Data/privacy cautions

Snippets:
[Paste safe snippets]
```

### Human review checks

- Were snippets properly anonymised?
- Did the tool overgeneralise from too little evidence?
- Are product facts accurate?
- What needs product owner review?

## Card C2 — Help-centre article outline

### Use when

You have a known support issue and need a first draft article structure.

### Prompt

```text
You are helping draft a help-centre article outline for support review.

Task: Create an article outline for [support topic].

Context:
- Product/service: [product]
- User problem: [problem]
- Known facts: [approved facts]
- Things not to promise: [limits]
- Audience knowledge level: [beginner/intermediate]

Constraints:
- Do not invent features, settings, timelines, or support commitments.
- Use plain language.
- Include escalation guidance.
- Mark any product facts that need confirmation.

Output format:
- Proposed title
- Article purpose
- Section outline
- Draft answer for top questions
- Escalation notes
- Product/support review checklist
```

### Human review checks

- Are all steps accurate in the product?
- Are screenshots needed?
- Does the article overpromise support response?
- Is escalation guidance policy-compliant?

## Card C3 — Rewrite technical explanation plainly

### Use when

A support answer is accurate but hard for customers to understand.

### Prompt

```text
You are helping rewrite a support explanation in plain language.

Task: Rewrite the explanation below for [customer type].

Context:
- Product/service: [product]
- Customer issue: [issue]
- Required facts to preserve: [facts]
- Tone: helpful, clear, not patronising

Constraints:
- Do not change the technical meaning.
- Do not add troubleshooting steps unless provided.
- Do not promise outcomes or timelines not approved.
- Include a short "what to do next" section if supported by the facts.

Output format:
- Plain-language explanation
- What changed
- Facts preserved
- Questions for product/support review

Original explanation:
[Paste approved explanation]
```

### Human review checks

- Did the rewrite stay accurate?
- Is the tone appropriate for a frustrated customer?
- Are support commitments correct?
- Does this need product review?

## Card C4 — Escalation checklist

### Use when

Support agents need a consistent way to decide when to escalate.

### Prompt

```text
You are helping a support lead draft an escalation checklist.

Task: Create a checklist for when support agents should escalate [issue type].

Context:
- Product/service: [product]
- Issue type: [issue]
- Current escalation route: [route]
- Known policy or SLA: [policy/SLA]
- Information agents may safely collect: [list]

Constraints:
- Do not invent SLA, severity levels, or policy rules.
- Avoid requesting unnecessary personal or sensitive data.
- Mark missing policy details as questions.
- Keep the checklist easy to use during a ticket.

Output format:
1. Escalate immediately if...
2. Gather before escalation
3. Do not collect
4. Suggested customer wording
5. Questions for support lead/product owner
```

### Human review checks

- Are escalation criteria authorised?
- Does the checklist collect too much data?
- Is the customer wording accurate?
- Does this align with support policy?

---

# Cross-lane cards

These cards work in any lane.

## Card X1 — Improve my prompt

### Use when

A participant has written a vague prompt and wants to improve it safely.

### Prompt

```text
You are helping me improve a workplace AI prompt before I use it.

Task: Review my draft prompt and rewrite it using this frame:
Role → Task → Context → Constraints → Output format → Review criteria.

Context:
- My role/team: [role/team]
- Task I want help with: [task]
- Data sensitivity: [public / internal / confidential / personal / unsure]
- Tool I plan to use: [tool]

Constraints:
- If the data sensitivity suggests I should not use this tool, warn me clearly.
- Do not complete the original work yet.
- Ask clarifying questions if needed.
- Include review checks for the final output.

Output format:
1. Data/tool caution
2. Improved prompt
3. Clarifying questions
4. Review checklist

My draft prompt:
[Paste prompt]
```

### Human review checks

- Did the tool warn appropriately about sensitive data?
- Is the improved prompt too long for the task?
- Are the review criteria useful?

## Card X2 — Review AI output before use

### Use when

You have an AI-generated draft and need to decide what can be used.

### Prompt

```text
You are helping me review an AI-generated workplace draft before I use it.

Task: Critically review the draft for accuracy, assumptions, missing context, privacy, tone, bias/fairness, and human verification needs.

Context:
- Intended audience: [audience]
- Purpose: [purpose]
- Source material used: [source summary]
- Things that must be true/approved: [list]

Constraints:
- Do not assume the draft is correct.
- Do not invent sources.
- Separate minor edits from serious issues.
- Recommend what a human should verify.

Output format:
1. Safe to use? [Yes / Yes with edits / No / Unsure]
2. Serious issues
3. Minor improvements
4. Unsupported claims or assumptions
5. Privacy/data concerns
6. Human verification checklist

AI draft:
[Paste draft]
```

### Human review checks

- Are serious issues actually serious?
- What source checks are required?
- Does the draft need expert, legal, HR, product, or brand review?

## Card X3 — Turn a task into a workflow step

### Use when

A prompt works once and you want to make it repeatable.

### Prompt

```text
You are helping turn a one-off AI-assisted task into a safe repeatable workflow step.

Task: Create a workflow note for using AI at one step of [process].

Context:
- Process: [process]
- AI-supported step: [step]
- Human owner: [role]
- Approved tool: [tool]
- Data allowed: [allowed data]
- Data not allowed: [forbidden data]

Constraints:
- Keep the human decision/review point explicit.
- Do not automate high-risk decisions.
- Include stop conditions: when not to use AI.
- Make it simple enough for a team agreement.

Output format:
1. Workflow step name
2. When to use AI
3. Approved input data
4. Prompt pattern
5. Human review checklist
6. Stop conditions
7. Owner and review rhythm
```

### Human review checks

- Is the tool approved for the data?
- Is there a clear review point?
- Could this accidentally become automation without oversight?
- Who maintains the workflow note?

## Card X4 — Use-case shortlist

### Use when

A team has many ideas and needs to choose sensible first experiments.

### Prompt

```text
You are helping a team prioritise AI use-case ideas for safe first experiments.

Task: Score the use cases below using value, risk/control need, ease, owner clarity, and safe first test.

Context:
- Team: [team]
- Approved tools: [tools]
- Data boundaries: [boundaries]
- Time available for testing: [time]

Constraints:
- Do not recommend high-risk automation as a first experiment.
- Prefer reversible, low-data-sensitivity tests.
- Mark ideas that need policy/sponsor approval.
- Do not invent business value or effort data; use relative ratings.

Output format:
- Scoring table
- Recommended first 1–3 experiments
- Not-yet list with reasons
- Sponsor/policy questions
- 7-day next action

Use-case ideas:
[Paste list]
```

### Human review checks

- Are value ratings based on evidence or guesswork?
- Are risks underplayed?
- Is there an owner for each test?
- Is the first step small enough?

---

# Facilitator guidance

## What good participant prompts usually include

- A named work situation.
- A clear output format.
- A real audience.
- Constraints on tone, length, and claims.
- A data boundary.
- Instructions not to invent facts.
- A review checklist.

## Common prompt problems to coach

| Problem | Coaching question |
|---|---|
| Too vague | “What would a capable colleague need to know before doing this?” |
| No audience | “Who will read or use the output?” |
| No constraints | “What must it avoid?” |
| No data boundary | “What information should not go into this tool?” |
| Asks AI to decide | “What should the human decide after reviewing options?” |
| No output format | “Would a table, checklist, email, or brief be easier to review?” |
| No review criteria | “How will you know whether the output is safe and useful?” |

## Safe adaptation language for participants

If someone brings live work into the room, suggest:

```text
Before using this in a public AI tool, replace real names, organisations, figures, account details, personal information, and sensitive context with synthetic placeholders. If the meaning depends on confidential details, use an approved internal tool or do not use AI for this task in the workshop.
```

## Closing reminder for the handout

> A good prompt does not remove the need for judgement. It makes the work easier to review.
