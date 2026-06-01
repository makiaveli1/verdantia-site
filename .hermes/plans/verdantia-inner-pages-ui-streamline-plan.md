# Verdantia Inner Pages UI + Messaging Streamline Plan

> Working plan for the non-home page upgrade pass. Landing page is intentionally excluded.

## Goal
Make every non-home Verdantia page feel like a premium, page-specific surface rather than a centered PDF: wider desktop use, stronger page identity, less repeated messaging, clearer CTAs, and better movement through the experience.

## Streamlined journey

1. `/offers` — team offer decision board. Primary job: compare the team ladder. Primary CTA: compare team offers / view workshop.
2. `/offers/practical-ai-workshop` — flagship team workshop sales/qualification page. Primary CTA: request workshop call.
3. `/pathfinder` — decision utility. Primary job: complete the tool and carry a brief into contact. Primary CTA: start Pathfinder / send brief.
4. `/learning` — individual professional learning lane. Primary CTA: request lab availability.
5. `/resources` — tangible proof/material preview page. Primary CTA: view workshop details.
6. `/company` — founder trust and delivery philosophy. Primary CTA: request a practical AI call; secondary: view workshop.
7. `/contact` — enquiry workspace. Primary CTA: review email draft.
8. `/products` — noindex quiet prototype/resource-shelf page. Keep subordinate to resources/offers; do not let it compete as a product promise.

## Copy rules

- Use “lightest useful” sparingly; it is a philosophy, not a repeated slogan.
- Stop explaining the same team/individual split on every page.
- Avoid repeated stacks of “workflow, safe, practical, review, prompts, materials” in every section.
- Each page gets its own vocabulary: decision board, workshop bench, resource library, learning lab, founder editorial, enquiry workspace, cockpit.
- Keep automation downstream and honest.
- Keep contact form language honest: draft prepared, not sent.

## Implementation steps

1. Add page classes where missing (`products-page`, `contact-page`) and strengthen page-specific copy/CTA structure.
2. Add a final scoped CSS layer for the inner-page route system: width tokens, route identity, wide grids, tactile surfaces, reduced-motion guardrails.
3. Trim/rewrite repeated page sections to reduce chooser overload and clarify CTA hierarchy.
4. Generate/use extra atmospheric assets only where they create page identity or background emphasis.
5. Verify with lint, typecheck, build, route smoke tests, browser screenshots, overflow, console, accessibility probes, and rendered copy scans.
