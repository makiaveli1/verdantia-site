# Participant quick reference — Practical AI at Work

[PARTICIPANT HANDOUT]

Use this page when you are deciding whether to use AI for a task, writing a prompt, or checking an output before using it.

## 1. Start with the work, not the tool

Before asking “which AI tool should I use?”, ask:

```text
What work am I improving?
What data is involved?
What could go wrong if the output is poor?
Who reviews the result before it is used?
```

Use the Verdantia adoption spine:

```text
Work → Tool → Data → Prompt → Review → Next action
```

If one step is unclear, pause before moving on.

## 2. Good first uses for AI

AI is often useful for:

- drafting a first version of text;
- rewriting unclear text in plain English;
- summarising non-sensitive notes or documents;
- brainstorming options;
- creating checklists or process steps;
- comparing approaches;
- preparing meeting agendas;
- spotting assumptions or questions to verify.

AI is not a safe shortcut for high-stakes decisions, confidential data handling, legal/medical/financial judgement, HR decisions, safeguarding, compliance decisions, or anything that materially affects a person’s rights, access, or wellbeing.

## 3. Data boundary: what not to paste into unapproved tools

Do not put the following into public or unapproved AI tools:

- client or customer data;
- employee, HR, or personal data;
- financial records;
- legal, medical, safeguarding, or welfare material;
- passwords, API keys, tokens, or credentials;
- confidential documents, contracts, pricing, procurement, or strategy;
- unpublished intellectual property;
- anything your organisation has not approved for that tool.

Safer practice:

- use synthetic examples;
- anonymise real examples properly;
- use approved public information;
- use organisation-approved AI tools for internal data;
- ask the policy owner if unsure.

Quick test:

> If you would not comfortably put it into an external website, do not put it into an unapproved AI tool.

## 4. The workplace prompt frame

A useful prompt usually includes:

1. **Role** — what perspective should the AI take?
2. **Task** — what exactly should it do?
3. **Context** — what background does it need?
4. **Constraints** — what must it avoid or respect?
5. **Output format** — what should the answer look like?
6. **Review criteria** — what should be checked before use?

### Reusable prompt template

```txt
Act as [role or perspective].

Task: [specific task].

Context: [audience, situation, goal, relevant background].

Constraints:
- Do not include confidential, personal, client, financial, legal, or sensitive information.
- Use only the information provided. If something is missing, say what is missing.
- Keep the tone [tone] and suitable for [audience].

Output format:
- [bullets / table / email / checklist / decision brief / agenda / other]

Before finalising, flag:
- assumptions
- risks
- facts or sources to verify
- anything a human owner should decide
```

## 5. Weak prompt → stronger prompt

Weak:

```txt
Write an email about the new process.
```

Stronger:

```txt
Act as an operations manager writing to a mixed internal team.

Task: draft a clear email explaining a new expense approval process.

Context: the current problem is inconsistent submissions and missing receipts. The goal is to reduce back-and-forth and make the process easier to follow.

Constraints:
- Keep it calm and practical.
- Do not blame staff.
- Use plain English.
- Include a short bullet list of what changes from Monday.

Output format:
- subject line
- email body under 250 words
- 3-item checklist employees can follow

Before finalising, flag anything that should be confirmed with Finance.
```

## 6. Ask for options when judgement matters

Instead of asking AI for one answer, ask it to show alternatives:

```txt
Give me three possible approaches to [task/problem].
For each one, include:
- when it is useful
- risks
- effort level
- what to verify before choosing it
Then recommend the safest first step.
```

This keeps AI in the role of support, not final decision-maker.

## 7. Review before using AI output

Before using, sharing, or acting on AI output, check:

| Check | Ask |
|---|---|
| Accuracy | Are names, dates, facts, numbers, links, and claims correct? |
| Context | Did I give enough background? Does it fit our actual situation? |
| Assumptions | What did it assume or invent? |
| Sources | Does this need a current source, internal document, or expert check? |
| Privacy | Does it include sensitive, private, or confidential information? |
| Tone | Is it right for the audience and relationship? |
| Bias/fairness | Could it create unfair, exclusionary, or harmful treatment? |
| Ownership | Who is responsible for the final decision or message? |

Use this decision:

- Safe to use after light edit.
- Needs fact check.
- Needs manager or specialist review.
- Needs policy/data approval.
- Do not use.

## 8. Tool fit by task

| Task | Better tool type | Human review needed |
|---|---|---|
| Draft a non-sensitive internal update | Approved general AI assistant or Copilot | Tone, facts, policy |
| Summarise meeting notes | Approved internal/Copilot-style tool | Decisions, owners, missing context |
| Research an external topic | Search/source-aware tool plus manual checking | Source quality, currency, claims |
| Rewrite a process note | Approved assistant | Accuracy, audience fit |
| Analyse sensitive internal data | Approved internal tool only | Data rules, accountable owner |
| Make a high-stakes people, legal, financial, medical, or compliance decision | Do not rely on AI as decision-maker | Specialist/human decision process |

## 9. Turn a task into a workflow habit

A useful AI workflow is specific:

```text
Use AI at this step,
with this data boundary,
using this prompt pattern,
with this review point,
owned by this person/team.
```

Example:

> Use AI to turn approved meeting notes into a draft action tracker, with no personal or confidential details added, reviewed by the meeting owner before sharing.

## 10. Your 7-day safe test

Choose one small, low-risk thing to test.

```txt
One safe task I will test:


Data I will not use:


How I will review the output before using it:


Who owns the final decision or message:

```

A good first experiment is:

- low data sensitivity;
- useful but not high-stakes;
- easy to review;
- owned by a named person or team;
- easy to stop or change;
- clear about what success looks like.

## 11. One sentence to remember

> AI can help with drafts, structure, and options — but people remain responsible for context, data boundaries, judgement, and final use.
