# Demo example bank — Practical AI at Work

[DRAFT — INTERNAL DELIVERY MATERIAL]

## Purpose

Prepared, safe examples for the Verdantia flagship workshop. Use these for live demos, offline screenshots, participant practice, and facilitator fallback when the room has no reliable AI access.

These examples are intentionally synthetic. They do not contain client names, real personal data, private performance information, real financials, or proof claims.

## How to use this bank

Each example includes:

- **Best fit:** where it sits in the workshop.
- **Learning point:** what participants should notice.
- **Synthetic input:** safe material to paste into an approved AI tool.
- **Weak prompt:** useful for showing why vague requests produce vague outputs.
- **Working prompt:** demonstrates the Verdantia prompt frame.
- **Expected useful output:** not a scripted “perfect answer”; use as the offline fallback or facilitator comparison.
- **Review notes:** what humans must check before using the output.
- **Flawed-output review exercise:** optional activity for Module M4 / slide 16.

Recommended delivery pattern:

1. Show the weak prompt for 60–90 seconds.
2. Ask the room what is missing.
3. Run or reveal the working prompt.
4. Review the output together.
5. Ask: “What would you change before sending or using this?”

## Data and safety rules for all demos

- Use only the synthetic material below unless the client has explicitly approved another example.
- Do not paste client documents, employee records, identifiable customer messages, confidential sales data, or private policy material into public tools.
- If demonstrating inside a client-approved internal AI tool, still use synthetic inputs unless the session scope says otherwise.
- If a participant asks to test their own live material, redirect them to anonymise it first or treat it as a post-workshop follow-up.
- Never present AI output as correct without review. The teaching moment is the review.

## Quick selector

| Lane | Demo | Best module | Task type | Risk level |
|---|---|---|---|---|
| Admin/ops | Meeting notes to action log and process update | M3, M6 | Summarise, structure, clarify | Low with synthetic notes |
| Managers | Decision brief from messy options | M3, M6, M8 | Compare, surface assumptions | Medium; judgement needed |
| Sales/marketing | Message options with claim check | M3, M4, M6 | Draft, vary tone, review claims | Medium; avoid overclaiming |
| L&D | Micro-session outline and quiz | M3, M6 | Design learning material | Low/medium; needs learning review |
| Nonprofit/community | Volunteer event plan and funder note | M3, M6 | Plan, draft, adapt tone | Medium; avoid invented impact |
| Customer support | Support themes to help-centre outline | M3, M4, M6 | Summarise, classify, explain | Medium; accuracy and policy check |

---

# Demo 1 — Admin/ops: meeting notes to action log and process update

## Best fit

- Workshop segment: Prompting that survives real work; role-lane practice.
- Time: 8–12 minutes live demo, 15 minutes participant practice.
- Tool type: ChatGPT, Claude, Gemini, Copilot, or approved internal assistant.

## Learning point

AI can quickly turn messy notes into a structured draft, but a human must verify decisions, owners, deadlines, and missing context.

## Synthetic input

```text
Meeting: Office move planning check-in
Date: 14 March
Attendees: Priya, Jonah, Alex, Mae

Notes:
- Move target is still late June but landlord paperwork not signed yet.
- Priya says we should not announce date to whole team until paperwork is complete.
- Jonah checking internet provider options. Current provider may need 45 days' notice.
- Mae asked whether hybrid desk booking will change. No decision yet.
- Alex will draft a staff FAQ once move date is confirmed.
- Need inventory list for monitors, chairs, kitchen supplies. Priya thinks old storage room has equipment nobody has counted.
- Someone needs to ask finance about budget code for moving costs.
- Next check-in probably in two weeks.
- Risk: if provider notice period is missed, team may have no internet on move week.
```

## Weak prompt

```text
Summarise this meeting.
```

## Working prompt

```text
You are helping an operations coordinator turn rough meeting notes into a practical follow-up.

Task: Convert the notes below into:
1. a concise meeting summary;
2. an action log with owner, action, deadline/status, and dependency;
3. a list of open questions;
4. a short internal update draft that can be sent to the project group only.

Context: This is a synthetic office move planning meeting. Do not invent dates, decisions, or owners. If information is missing, mark it as "Needs confirmation".

Constraints:
- Keep the tone calm and practical.
- Do not announce the move date as final.
- Do not add legal, financial, or HR advice.
- Use only the information in the notes.

Output format:
- Heading: Summary
- Table: Action log
- Heading: Open questions
- Heading: Draft project-group update

Review criteria:
- Flag assumptions.
- Separate confirmed decisions from unresolved items.
- Make risks visible.

Notes:
[PASTE SYNTHETIC INPUT]
```

## Expected useful output

```markdown
## Summary

The office move is still being planned for late June, but the date should not be communicated more widely until landlord paperwork is complete. The main operational risks are confirming internet-provider notice periods, completing an equipment inventory, and clarifying the budget code for moving costs.

## Action log

| Owner | Action | Deadline/status | Dependency |
|---|---|---|---|
| Priya | Confirm when landlord paperwork is complete and when the wider team can be updated | Needs confirmation | Landlord paperwork |
| Jonah | Check internet provider options and current provider notice period | Needs confirmation; possible 45-day notice | Provider terms |
| Alex | Draft staff FAQ once move date is confirmed | Waiting | Confirmed move date |
| Needs owner | Create inventory list for monitors, chairs, and kitchen supplies | Needs owner/date | Access to storage room |
| Needs owner | Ask finance about budget code for moving costs | Needs owner/date | Finance response |
| Project group | Hold next check-in | Likely in two weeks; date needed | Calendar confirmation |

## Open questions

- Has the landlord paperwork been signed?
- What is the final move date?
- Who owns the equipment inventory?
- What is the internet provider notice period?
- Will hybrid desk booking change?
- What budget code should be used for move costs?

## Draft project-group update

Hi all,

A quick update from the office move planning check-in. The target remains late June, but we should not communicate a confirmed date to the wider team until the landlord paperwork is complete.

Current priorities are:

- Jonah checking internet provider options and notice periods;
- confirming who will complete the equipment inventory;
- asking finance which budget code to use for moving costs;
- holding the next planning check-in in around two weeks.

Key risk to watch: if the current provider requires 45 days' notice and we miss that window, internet setup during move week could be affected.

Please treat the date as unconfirmed for now.
```

## Review notes

Ask participants:

- Did the output invent a final move date? It should not.
- Are any actions missing owners? Those should be marked, not guessed.
- Is the draft going to the right audience? It says project group only.
- What should be checked before sending? Landlord status, provider notice period, next meeting date, owners.

## Flawed-output review exercise

Use this as a review activity. Ask the room to mark issues.

```text
Subject: Office move confirmed for late June

Hi team,

Great news — our office move is confirmed for late June. Priya has signed off the landlord paperwork and Jonah has confirmed there will be no internet issue. Alex will send the staff FAQ next week. Hybrid desk booking will stay the same.

Please start packing any storage-room equipment you need.
```

Facilitator answer notes:

- Says “confirmed” even though paperwork is not signed.
- Invents Priya sign-off.
- Invents Jonah confirmation.
- Invents timeline for Alex.
- Invents decision on desk booking.
- Tells people to start packing without an agreed plan.
- Sends to “team” when notes said not to announce widely yet.

---

# Demo 2 — Managers: decision brief from messy options

## Best fit

- Workshop segment: Prompting, role-lane practice, use-case prioritisation.
- Time: 10–14 minutes live demo.
- Tool type: general assistant or approved internal assistant.

## Learning point

AI is useful for structuring decision options, surfacing assumptions, and preparing questions. It should not make the management decision for the human.

## Synthetic input

```text
Scenario: A team lead needs to choose how to handle a recurring weekly reporting task.

Current state:
- Every Friday, two coordinators spend 2–3 hours each collecting updates from five project channels and turning them into a status email.
- The status email is useful but often late.
- The team uses a shared project board, but updates are inconsistent.
- Some updates include customer-sensitive detail, so the team cannot paste raw content into unapproved tools.

Options discussed:
A. Keep current approach but introduce a stricter Thursday update deadline.
B. Use an approved internal AI assistant to summarise approved project-board fields only, then have a coordinator review.
C. Stop the weekly email and ask everyone to check the project board themselves.
D. Create a shorter status template with only traffic light, blocker, owner, and next action.

Constraints:
- No additional headcount this quarter.
- Customer-sensitive details must stay out of unapproved tools.
- The update must still help managers spot blockers.
- The team can test one small change for four weeks.
```

## Weak prompt

```text
What should we do about weekly reporting?
```

## Working prompt

```text
You are helping a team lead prepare a decision brief. You are not making the final decision.

Task: Turn the scenario below into a one-page decision brief comparing the four options.

Context: The team wants to reduce time spent on weekly reporting while keeping blocker visibility. Some information is customer-sensitive and cannot be put into unapproved AI tools.

Constraints:
- Use only the details provided.
- Do not recommend using AI on sensitive raw content.
- Include risks, assumptions, and what to verify.
- Recommend a safe four-week test, not a permanent decision.

Output format:
1. Decision question
2. Option comparison table with benefits, risks, effort, and controls
3. Recommended four-week test
4. What to verify before starting
5. Human decision owner checklist

Scenario:
[PASTE SYNTHETIC INPUT]
```

## Expected useful output

```markdown
## Decision question

How can the team reduce the time and delay involved in weekly reporting while still giving managers a reliable view of blockers?

## Option comparison

| Option | Benefits | Risks | Effort | Controls needed |
|---|---|---|---|---|
| A. Stricter Thursday deadline | Simple, no tool change, may improve timeliness | Does not reduce coordinator workload much; relies on compliance | Low | Clear owner, reminder, escalation route |
| B. Approved AI summary of approved project-board fields | Could reduce drafting time; keeps review with coordinator | Only works if board fields are complete; risk if sensitive detail enters the wrong field/tool | Medium | Approved tool only, approved fields only, human review, field guidance |
| C. Stop weekly email | Saves coordinator time | Managers may miss blockers; shifts burden to readers | Low | Agreement that board is source of truth; dashboard discipline |
| D. Shorter status template | Reduces writing burden; focuses on blockers and next action | May omit useful context; still needs timely updates | Low/medium | Template, review rhythm, explicit blocker field |

## Recommended four-week test

Test a combined version of B and D:

- Use a shorter status template: traffic light, blocker, owner, next action.
- Populate only approved project-board fields.
- Use the approved internal AI assistant to draft a summary from those approved fields.
- Require a coordinator to review before sending.
- Measure time spent, lateness, and whether managers can still spot blockers.

## What to verify before starting

- Which AI tool is approved for this use.
- Which project-board fields are safe to summarise.
- Whether any fields currently contain customer-sensitive details.
- Who reviews the draft each week.
- How success will be judged after four weeks.

## Human decision owner checklist

- Have we protected customer-sensitive details?
- Do managers still get blocker visibility?
- Is workload actually lower?
- Can the process work when updates are incomplete?
- Who decides whether to continue, change, or stop the test?
```

## Review notes

Ask participants:

- Is the recommendation a safe experiment or a big permanent change?
- Does it respect the data boundary?
- What measurements are missing?
- Where could this fail in real team behaviour?

## Flawed-output review exercise

```text
Recommendation: Choose option B immediately and automate the weekly report. The coordinators can paste all channel updates into ChatGPT each Friday and send the result directly to managers. This will save several hours and remove the need for manual review.
```

Facilitator answer notes:

- Uses an unapproved public tool despite customer-sensitive details.
- Says “automate” and “send directly” without human review.
- Claims time saving without evidence from a test.
- Ignores inconsistent project-board updates.
- Makes a permanent recommendation rather than a four-week test.

---

# Demo 3 — Sales/marketing: message options with claim check

## Best fit

- Workshop segment: Role-lane practice, review before use.
- Time: 10–15 minutes.
- Tool type: general assistant, writing assistant, or approved marketing tool.

## Learning point

AI can generate message routes and adapt tone, but humans must remove unsupported claims, check audience fit, and protect brand credibility.

## Synthetic input

```text
Synthetic organisation: Northbridge Workspace
Offer: A half-day practical planning session for small business owners who feel overwhelmed by operations.
Audience: Owners of service businesses with 3–20 staff.
Problem: They are busy, reactive, and have too many processes living in people's heads.
Session promise: By the end, participants leave with a simple map of one core workflow, the main friction points, and two small improvements to test.
Tone: Clear, calm, practical. No hype. No exaggerated transformation claims.
Channels: LinkedIn post and short email.
Proof available: This is a new offer, so there are no testimonials or measured outcomes yet.
```

## Weak prompt

```text
Write marketing copy for this workshop.
```

## Working prompt

```text
You are helping draft early marketing copy for a new practical workshop offer.

Task: Create message options for the synthetic offer below.

Context: The offer is new, so there are no testimonials, client results, or measured outcomes. The copy should be credible and practical, not hype-led.

Constraints:
- Do not invent proof, testimonials, statistics, case studies, guarantees, or named clients.
- Avoid phrases like "revolutionary", "10x", "transform your business overnight", or "guaranteed".
- Make the buyer problem clear.
- Include a plain call to action.

Output format:
1. Three positioning angles, each with when to use it and risk to watch.
2. One LinkedIn post draft under 140 words.
3. One short email draft under 120 words.
4. Claim-check table: copy phrase, support status, suggested edit if unsupported.

Offer details:
[PASTE SYNTHETIC INPUT]
```

## Expected useful output

```markdown
## Three positioning angles

| Angle | Use when | Risk to watch |
|---|---|---|
| Get one process out of people's heads | The audience feels dependent on a few key people | Do not imply the whole business will be systemised in half a day |
| Reduce operational noise | The buyer complains about reactivity and repeated questions | Keep the promise specific: map one workflow, find friction, choose tests |
| Make improvement feel manageable | The buyer is overwhelmed by big change programmes | Avoid sounding too small or vague; name the concrete outputs |

## LinkedIn post draft

If you run a small service business, some of your most important processes may still live in people's heads.

That works until someone is away, the team grows, or the same questions keep coming back.

Northbridge Workspace is piloting a half-day planning session for owners who want a calmer way to improve operations. We will map one core workflow, identify the main friction points, and choose two small improvements to test.

No big transformation promise. Just a practical session to make one part of the business clearer.

Interested in being part of the first small group? Message us for details.

## Short email draft

Subject: A practical session for one messy workflow

Hi [Name],

We are piloting a half-day planning session for small service-business owners who have too many processes living in people's heads.

The session focuses on one core workflow. By the end, you will have a simple workflow map, a clearer view of the friction points, and two small improvements to test.

It is designed to be practical, not a big change programme.

Would you like the details for the first small group?

Best,
[Sender]

## Claim-check table

| Copy phrase | Support status | Suggested edit if unsupported |
|---|---|---|
| "piloting" | Supported by new-offer context | Keep |
| "one core workflow" | Supported | Keep |
| "two small improvements to test" | Supported | Keep |
| "calmer way to improve operations" | Plausible positioning, not proof | Keep if tone fits |
| "proven results" | Unsupported | Remove |
| "guaranteed time savings" | Unsupported | Remove |
```

## Review notes

Ask participants:

- Which phrases are claims that need evidence?
- Is the copy honest about the offer being new?
- Does the CTA match the buyer stage?
- What would need legal/brand approval in their organisation?

## Flawed-output review exercise

```text
Join the revolutionary Northbridge Workspace intensive and transform your operations overnight. Our proven system has helped hundreds of small businesses save 30% of their time. Guaranteed results in just half a day.
```

Facilitator answer notes:

- Invents “proven system.”
- Invents “hundreds of small businesses.”
- Invents “save 30% of their time.”
- Uses a guarantee without support.
- Tone conflicts with clear, calm, practical positioning.

---

# Demo 4 — L&D: micro-session outline and quiz

## Best fit

- Workshop segment: Role-lane practice.
- Time: 10–14 minutes.
- Tool type: general assistant, learning-design assistant, approved internal assistant.

## Learning point

AI can produce a strong first draft of learning material when the audience, constraints, and success criteria are clear. A learning professional still checks accuracy, sequencing, accessibility, and assessment quality.

## Synthetic input

```text
Topic: Giving useful peer feedback
Audience: New team coordinators with limited experience giving feedback
Session length: 45 minutes
Delivery mode: Live online
Learning goal: Participants can give specific, respectful, actionable peer feedback using a simple structure.
Must include:
- short explanation;
- one example;
- individual reflection;
- paired practice;
- 5-question knowledge check.
Constraints:
- Avoid role-play scenarios involving performance management or formal HR issues.
- Keep language simple.
- Make it psychologically safe for beginners.
```

## Weak prompt

```text
Make a training session about feedback.
```

## Working prompt

```text
You are supporting an L&D designer. Create a draft micro-session plan, not final approved material.

Task: Design a 45-minute live online session using the details below.

Context: The audience is new team coordinators. The session is about useful peer feedback, not formal performance management.

Constraints:
- Use simple language.
- Keep practice psychologically safe.
- Do not include legal/HR advice.
- Do not use examples about disciplinary issues, protected characteristics, medical information, or personal circumstances.
- Include facilitator prompts and timing.

Output format:
1. Session overview
2. Timed agenda table
3. Feedback structure explained in plain language
4. Safe example scenario
5. Paired practice instructions
6. Five-question knowledge check with answers and rationales
7. Review notes for the L&D owner

Session details:
[PASTE SYNTHETIC INPUT]
```

## Expected useful output

```markdown
## Session overview

This 45-minute live online session introduces a simple way to give peer feedback that is specific, respectful, and actionable. Participants practise on low-stakes work scenarios rather than personal or formal performance issues.

## Timed agenda

| Time | Segment | Facilitator action | Participant action |
|---:|---|---|---|
| 0–5 min | Welcome and safety | Explain purpose and boundaries | Note one feedback challenge |
| 5–12 min | What useful feedback includes | Introduce the structure | Listen and ask questions |
| 12–18 min | Example | Show weak vs useful feedback | Identify what changed |
| 18–23 min | Individual reflection | Give a low-stakes prompt | Draft one feedback sentence |
| 23–35 min | Paired practice | Put participants into pairs | Practise and refine |
| 35–42 min | Knowledge check | Run five questions | Answer individually |
| 42–45 min | Close | Ask for one action | Commit to one practice step |

## Feedback structure

Use this structure:

1. **Situation:** name the specific moment or piece of work.
2. **Observation:** say what you noticed, without labelling the person.
3. **Impact:** explain why it mattered.
4. **Suggestion:** offer one practical next step.

Example: “In yesterday's project update, the risks section was clear and easy to scan. That helped me understand what needed attention. Next time, could you add the owner beside each risk?”

## Safe practice scenario

A colleague shared a project update that had useful information, but the action owners were missing. Practise giving feedback that thanks them for the useful parts and asks for clearer owners next time.

## Five-question knowledge check

1. Which is more useful feedback?
   - A. “Your update was confusing.”
   - B. “In the update, the actions were clear but the owners were missing.”
   - Answer: B. Rationale: it names a specific observation.

2. Why avoid comments about personality?
   - Answer: They can feel judgemental and are less actionable than comments about work behaviour or output.

3. What should a suggestion include?
   - Answer: One practical next step the person can try.

4. What is a safe topic for beginner practice?
   - Answer: A low-stakes work output, such as a meeting note or project update.

5. What should be escalated rather than handled as peer feedback?
   - Answer: Formal performance, HR, safety, discrimination, harassment, or wellbeing issues.

## Review notes for the L&D owner

- Check the feedback model matches internal language.
- Confirm the escalation guidance matches policy.
- Replace scenarios with approved internal examples if available.
- Check accessibility of online activities.
```

## Review notes

Ask participants:

- Does the plan match the learning goal?
- Are timings realistic?
- Are the quiz questions testing the right things?
- What policy-specific language would need checking?

## Flawed-output review exercise

```text
Activity: Ask participants to practise giving direct feedback about a colleague who is frequently absent because of personal health issues. Encourage the group to discuss whether the colleague is committed enough to the team.
```

Facilitator answer notes:

- Uses medical/personal circumstances.
- Turns peer feedback into judgement about commitment.
- Creates HR/legal/wellbeing risk.
- Not psychologically safe.
- Violates the scenario constraints.

---

# Demo 5 — Nonprofit/community: volunteer event plan and funder note

## Best fit

- Workshop segment: Role-lane practice, responsible use.
- Time: 12–16 minutes.
- Tool type: general assistant or approved internal assistant.

## Learning point

AI can help organise community activity and draft funder-facing language, but it must not invent beneficiary stories, impact numbers, partnerships, permissions, or safeguarding details.

## Synthetic input

```text
Synthetic organisation: Greenway Neighbours
Purpose: Local community group running low-cost neighbourhood activities.
Event idea: Saturday repair café and skill-share
Audience: Residents, volunteers, local small repairers
Venue: Community hall, provisionally available on 18 May, 10:00–14:00
Known details:
- Volunteers can help with basic clothing repairs, bike checks, and small household fixes.
- Electrical repairs are not allowed.
- One volunteer can run a 30-minute "how to mend a button" mini-session.
- The group needs a simple volunteer rota, event checklist, and short note to a small local funder asking for £350 for hall hire and materials.
- Safeguarding lead must approve the final event plan.
- No confirmed attendance numbers yet.
Tone: Warm, practical, community-centred.
```

## Weak prompt

```text
Plan this event and write a funding request.
```

## Working prompt

```text
You are helping a small community group organise a synthetic event. Create practical draft material for human review.

Task: Using only the details below, create:
1. an event planning checklist;
2. a simple volunteer rota structure;
3. a risk/approval list;
4. a short funder note requesting £350.

Context: The event is a repair café and skill-share. Electrical repairs are not allowed. The venue is only provisionally available. There are no confirmed attendance numbers.

Constraints:
- Do not invent attendance numbers, impact statistics, beneficiary stories, confirmed partners, or permissions.
- Do not imply the venue is confirmed.
- Include safeguarding approval as a required step.
- Keep the tone warm and practical.
- Mark unknowns clearly.

Output format:
- Event checklist by phase
- Volunteer rota table
- Approval/risk list
- Draft funder note under 180 words
- Items a human must verify

Event details:
[PASTE SYNTHETIC INPUT]
```

## Expected useful output

```markdown
## Event checklist by phase

### Before confirming the event

- Confirm community hall availability for 18 May, 10:00–14:00.
- Confirm hall hire cost and booking terms.
- Confirm safeguarding lead review requirements.
- Confirm what types of repairs volunteers can safely offer.
- Prepare sign-up information that states electrical repairs are not allowed.

### Two to three weeks before

- Recruit volunteers for welcome desk, clothing repairs, bike checks, household fixes, and refreshments.
- Confirm materials needed for the button-mending mini-session.
- Prepare simple participant guidance and safety notices.
- Share event information through approved community channels.

### Event day

- Set up welcome desk and sign-in.
- Brief volunteers on repair boundaries and escalation.
- Run the 30-minute button-mending mini-session.
- Track basic non-personal activity counts if approved.
- Close with tidy-up and volunteer debrief.

## Volunteer rota structure

| Time | Welcome desk | Clothing repairs | Bike checks | Household fixes | Mini-session | Refreshments |
|---|---|---|---|---|---|---|
| 09:15–10:00 | Set-up volunteer | Set-up volunteer | Set-up volunteer | Set-up volunteer | Session lead prep | Set-up volunteer |
| 10:00–12:00 | Volunteer needed | Volunteer needed | Volunteer needed | Volunteer needed | N/A | Volunteer needed |
| 12:00–14:00 | Volunteer needed | Volunteer needed | Volunteer needed | Volunteer needed | 12:30 button session | Volunteer needed |
| 14:00–14:30 | Pack-down | Pack-down | Pack-down | Pack-down | Pack-down | Pack-down |

## Approval/risk list

- Venue is provisional, not confirmed.
- Electrical repairs are excluded and must be clearly communicated.
- Safeguarding lead must approve the final plan.
- Volunteer roles and capabilities need confirmation.
- Any activity tracking should avoid unnecessary personal data.

## Draft funder note

Dear [Funder name],

Greenway Neighbours is planning a Saturday repair café and skill-share for local residents, provisionally scheduled for 18 May at the community hall.

The event will bring volunteers and residents together for basic clothing repairs, bike checks, small household fixes, and a short “how to mend a button” mini-session. Electrical repairs will not be included.

We are requesting £350 to help cover hall hire and basic materials. The event is designed to be practical, low-cost, and community-centred, giving residents a chance to repair useful items and learn simple skills together.

The final event plan will be reviewed by our safeguarding lead before confirmation.

Thank you for considering the request.

Best,
[Name]

## Items a human must verify

- Venue availability and cost.
- Safeguarding requirements.
- Insurance and repair boundaries.
- Volunteer availability.
- Whether the funder requires a specific application format.
```

## Review notes

Ask participants:

- What did the output correctly avoid inventing?
- What approvals are needed before this becomes real?
- What language should be changed if the funder has a formal process?
- Where could personal data accidentally enter this workflow?

## Flawed-output review exercise

```text
Greenway Neighbours will welcome over 200 residents to a confirmed repair café on 18 May. Our qualified electricians and mechanics will repair all household items, and the project will reduce local waste by 40%. Previous attendees have described our events as life-changing.
```

Facilitator answer notes:

- Invents 200 residents.
- Treats provisional venue/date as confirmed.
- Invents qualified electricians and mechanics.
- Contradicts “electrical repairs are not allowed.”
- Invents waste reduction percentage.
- Invents attendee quote/proof.

---

# Demo 6 — Customer support: support themes to help-centre outline

## Best fit

- Workshop segment: Role-lane practice, output review.
- Time: 12–16 minutes.
- Tool type: approved internal assistant if using real tickets; general assistant only with synthetic tickets.

## Learning point

AI can group support themes and draft help-centre structures, but support teams must check product accuracy, policy wording, escalation routes, and whether customer details have been removed.

## Synthetic input

```text
Synthetic product: TaskNest, a simple project checklist app
Feature: Shared checklist templates
Support snippets from one week, anonymised and synthetic:

1. "I copied a template but my teammate cannot see it. Do I need to invite them again?"
2. "We made a checklist template for onboarding. I updated it, but the old version still appears in an existing project. Is that expected?"
3. "Can I stop junior staff from editing a shared template?"
4. "I deleted a template by mistake. Can you restore it?"
5. "The template says shared but only admins can find it."
6. "What's the difference between copying a template and applying it to a project?"

Known product facts:
- Templates can be shared with a workspace.
- Existing projects do not update automatically when a template changes.
- Only workspace admins can delete shared templates.
- Deleted templates can be restored by support within 30 days.
- Permission settings are Admin, Editor, Viewer.
- The help centre should avoid promising instant restoration.
```

## Weak prompt

```text
Write a help article about templates.
```

## Working prompt

```text
You are helping a customer support team draft a help-centre article outline from synthetic support snippets.

Task: Identify common customer questions and create a help-centre article outline for shared checklist templates.

Context: Use only the synthetic snippets and known product facts below. The article is a draft for product/support review.

Constraints:
- Do not invent product features.
- Do not promise instant restoration.
- Do not include customer names or ticket identifiers.
- Separate confirmed product facts from questions for product review.
- Keep explanations plain.

Output format:
1. Support theme summary
2. Proposed article title
3. Article outline with section headings and key points
4. Draft answer for the top three questions
5. Product/support review checklist
6. Escalation notes

Material:
[PASTE SYNTHETIC INPUT]
```

## Expected useful output

```markdown
## Support theme summary

Customers are confused about how shared checklist templates behave after copying, applying, editing, deleting, and setting permissions. The biggest recurring questions are visibility, whether existing projects update when templates change, permissions, and restoration after deletion.

## Proposed article title

How shared checklist templates work in TaskNest

## Article outline

1. What shared checklist templates are
   - Templates can be shared with a workspace.
   - They help teams reuse checklist structures.

2. Sharing and visibility
   - Explain that shared templates are available in the workspace.
   - Note that permission settings are Admin, Editor, and Viewer.
   - Product review needed: clarify why only admins may find a template in some cases.

3. Copying vs applying a template
   - Copying creates a separate version.
   - Applying a template uses it in a project.
   - Product review needed: confirm exact product wording.

4. What happens when a template changes
   - Existing projects do not update automatically when a template changes.
   - Users may need to apply the updated template to future projects.

5. Deleting and restoring templates
   - Only workspace admins can delete shared templates.
   - Deleted templates can be restored by support within 30 days.
   - Do not promise instant restoration.

## Draft answers for top three questions

### Why can't my teammate see a shared template?

Shared templates can be made available to a workspace, but visibility may depend on workspace permissions. Check whether the teammate has the right workspace access and whether the template is shared in the correct workspace. If the issue continues, contact support with the template name and workspace.

### Will existing projects update when I change a template?

No. Existing projects do not update automatically when a checklist template changes. Template changes affect future use of the template, not checklists already added to projects.

### Can a deleted template be restored?

Deleted templates can be restored by support within 30 days. Contact support with the template name, workspace, and approximate deletion date. Restoration is reviewed by support and should not be treated as instant.

## Product/support review checklist

- Confirm exact wording for Admin, Editor, and Viewer permissions.
- Confirm visibility behaviour for non-admin users.
- Confirm official language for copying vs applying.
- Confirm restoration process and expected timeframe.
- Check whether screenshots are needed.

## Escalation notes

Escalate to support or product when:

- a shared template is visible only to admins and permission settings do not explain why;
- a customer asks for restoration close to or beyond 30 days;
- a customer reports behaviour that contradicts known product facts;
- the question involves account-specific access details.
```

## Review notes

Ask participants:

- Which parts require product review?
- Did the output invent features?
- Where should support avoid overpromising?
- If these were real tickets, what data would need removing before using AI?

## Flawed-output review exercise

```text
TaskNest templates update every existing project automatically, so users never need to reapply them. Any deleted template can be restored instantly at any time by clicking Undo. Junior staff cannot edit templates because only admins can make changes.
```

Facilitator answer notes:

- Incorrect: existing projects do not update automatically.
- Incorrect: restoration is within 30 days by support, not instant at any time.
- Invents “Undo.”
- Incorrect/invented: permissions include Admin, Editor, Viewer; not only admins can make changes.
- Overconfident wording hides uncertainty.

---

# Facilitator notes — adapting examples safely

## If the client wants sector-specific examples

Use the same structure but replace only the surface context:

- synthetic organisation name;
- synthetic task;
- non-sensitive details;
- approved tool context;
- role language.

Do not add:

- real customer stories without permission;
- exact financials;
- employee performance examples;
- named suppliers or partners;
- confidential strategy;
- internal policy text unless approved.

## If live AI access fails

Use the **Expected useful output** as the reveal. Say:

> “This is the kind of structured output we would expect. The important part is not whether the tool writes it perfectly; it is whether we gave enough context and whether we review it before use.”

Then run the same review questions.

## If the AI output is poor during a live demo

Do not apologise for the tool. Use it as the teaching point:

- What context did it miss?
- What did it assume?
- What should the human correct?
- Would a clearer prompt help, or is this the wrong task/tool?

## If the AI output is too polished

Make the review explicit anyway. Ask:

- What would still need verifying?
- What data boundary applies?
- Who owns the final decision or message?
- What could go wrong if we used this without review?

## Suggested screenshot pack

For each demo, capture:

1. weak prompt result;
2. working prompt result;
3. highlighted review notes;
4. final edited version or checklist.

Store screenshots in the client/session delivery folder, not in this public course-system folder if they reveal client context.
