# Verdantia course system v1

[DRAFT — INTERNAL DELIVERY SYSTEM — NOT FOR CLIENT DISTRIBUTION]

## Purpose

This folder turns Verdantia from “good bespoke workshop energy” into a repeatable delivery practice.

Verdantia should still feel tailored in the room. But the underlying material should not be reinvented every time. The model is:

```text
70% reusable core
20% audience / sector examples
10% client-specific language, tools, constraints, and follow-up
```

That gives Verdantia speed without becoming generic workshop slop.

## Core promise

Verdantia helps teams build practical AI working habits:

1. understand where AI can help;
2. understand where it can mislead;
3. prompt with clearer context and constraints;
4. review outputs before using them;
5. turn promising use cases into safe experiments.

## Course product stack

| Product | Format | Best for | Core deliverable |
|---|---:|---|---|
| AI Team Briefing | 60–90 min | Leaders and mixed teams needing a shared baseline | Shared language, risk map, next-step recommendation |
| Practical AI at Work | Half-day workshop | Teams already experimenting informally | Prompting practice, safe-use habits, role examples, use-case shortlist |
| Role Lab | 90–120 min module | A specific team/function | One role-specific workflow, prompts, review checklist |
| AI Adoption Day | Full day | Teams needing workshop + workflow mapping | Workshop, workflow map, use-case prioritisation, 30-day roadmap |
| AI Adoption Sprint | 2–4 weeks | Teams ready to operationalise 1–3 workflows | Discovery, training, workflow pack, review rules, adoption plan |
| Individual Learning Lab | 2 hours / cohort / clinic | Professionals and solo operators | Personal workflow map and starter prompts |

## What already exists

The current strongest asset is:

```text
docs/commercial/workshop-pack-v1/
```

That pack already includes:

- facilitator run sheet;
- participant worksheet;
- prompt practice worksheet;
- responsible-use checklist;
- use-case capture sheet;
- sponsor scoping form;
- follow-up summary template.

This course system builds on that rather than replacing it.

## File map

| File | Use |
|---|---|
| `course-map.md` | The product/curriculum architecture across briefings, workshops, role labs, and sprints |
| `practical-ai-at-work-course.md` | Flagship course blueprint for the half-day workshop |
| `module-library.md` | Reusable modules that can be assembled into workshops or role labs |
| `deck-skeleton-practical-ai-at-work.md` | Slide-by-slide deck skeleton for the flagship workshop |
| `demo-example-bank.md` | Six synthetic role-lane demos with weak/working prompts, facilitator notes, and review points |
| `role-lane-prompt-cards.md` | Reusable prompt cards for admin/ops, management, sales/marketing, L&D, nonprofit/community, and support |
| `flawed-output-review-exercises.md` | Participant exercises for spotting invented facts, missing context, tone issues, and unsafe assumptions |
| `safe-data-scenarios.md` | Data-boundary scenarios and facilitator guidance for safe/unsafe AI use decisions |
| `facilitator-speaker-notes.md` | Speaker notes for delivering the Practical AI at Work deck skeleton |
| `participant-quick-reference.md` | Participant-facing one-page style reference for prompt, review, data, and 7-day action habits |
| `post-session-email-templates.md` | Sponsor, participant, debrief, pilot, and follow-up email templates |
| `deck/practical-ai-at-work-deck.html` | First designed HTML deck artifact for browser delivery and later controlled export |
| `deck/practical-ai-at-work-v0.2.pptx` | 16-slide image-backed PowerPoint deck generated from controlled slide images |
| `deck/practical-ai-at-work-v0.2.pdf` | 16-page PDF delivery deck generated from controlled slide images |
| `deck/slide-images/*.png` | 1920×1080 source slide images used to build the PPTX/PDF |
| `deck/slide-contact-sheet.png` | Contact sheet for quick visual QA of all 16 slides |
| `visual-assets/*.svg` | Editable SVG concept diagrams for the adoption spine, prompt frame, and review loop |
| `visual-assets/generated/*.png` | Codex `image_gen` raster visuals for cover, role-lane practice, review, and data-boundary sections |
| `printable/*.pdf` | Printable participant/facilitator PDFs generated from the markdown materials |
| `generated-asset-manifest.md` | Manifest of generated artifacts, page counts, image dimensions, and quality notes |
| `client-customisation-brief.md` | Intake template for tailoring without starting from scratch |
| `materials-production-backlog.md` | What still needs to be created before polished client delivery |

## Delivery rule

Do not sell “bespoke” as “we make it up from nothing.” Sell it as:

> We use a proven practical AI adoption spine, then tailor the examples, tools, risks, and follow-up to your team.

That is credible. It is also much less likely to eat your calendar alive.
