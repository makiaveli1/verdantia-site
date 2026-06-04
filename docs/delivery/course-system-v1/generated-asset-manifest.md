# Generated asset manifest

[DRAFT — INTERNAL]

Generated on 2026-06-03 for the Verdantia `Practical AI at Work` workshop delivery kit.

## Deck artifacts

| File | Purpose | Verification |
|---|---|---|
| `deck/practical-ai-at-work-v0.2.pptx` | 16-slide image-backed PowerPoint deck for editing/presenting | ZIP inspection counted 16 slides |
| `deck/practical-ai-at-work-v0.2.pdf` | 16-page PDF deck export generated from controlled slide images | PDF object inspection counted 16 pages |
| `deck/slide-images/slide-01.png` … `slide-16.png` | Source slide images used to build PPTX/PDF | 16 images generated at 1920×1080 |
| `deck/slide-contact-sheet.png` | QA contact sheet for fast deck visual inspection | Visually inspected after layout fix |
| `deck/practical-ai-at-work-deck.html` | Earlier browser-native HTML deck artifact | Kept as editable browser artifact |

## Codex-generated raster images

Generated through Codex CLI built-in `image_gen`, not Hermes/FAL and not the OpenAI API fallback.

| File | Purpose | Dimensions |
|---|---|---:|
| `visual-assets/generated/workshop-cover-field-guide.png` | Cover / adoption-spine field-guide workbench visual | 1672×941 |
| `visual-assets/generated/role-lane-practice-map.png` | Role-lane workshop practice map visual | 1672×941 |
| `visual-assets/generated/review-before-use-table.png` | Review/checklist/safety desk visual | 1672×941 |
| `visual-assets/generated/safe-data-boundaries.png` | Safe/private data boundary visual | 1672×941 |

Prompt direction used across the image set:

> Premium editorial raster image for Verdantia's Practical AI at Work workshop delivery kit. Warm ivory paper, evergreen ink, sage accents, brass/gold route marks, practical workplace field-guide aesthetic, no robots, no fake UI text, no readable words, no logos, no people faces, no corporate stock-photo gloss.

## Editable vector diagrams

| File | Purpose |
|---|---|
| `visual-assets/adoption-spine.svg` | Deterministic adoption-spine diagram |
| `visual-assets/prompt-frame.svg` | Deterministic prompt-frame diagram |
| `visual-assets/review-loop.svg` | Deterministic review-before-use diagram |

## Printable handouts

| File | Pages |
|---|---:|
| `printable/participant-quick-reference.pdf` | 6 |
| `printable/role-lane-prompt-cards.pdf` | 33 |
| `printable/flawed-output-review-exercises.pdf` | 10 |
| `printable/safe-data-scenarios.pdf` | 9 |
| `printable/facilitator-speaker-notes.pdf` | 11 |
| `printable/post-session-email-templates.pdf` | 7 |

HTML versions also exist beside each PDF in `printable/` for editing/re-export.

## Known quality notes

- The generated images are intentionally abstract and avoid readable text/logos/faces.
- The deck is currently an image-backed PPTX. This gives reliable visual fidelity. If deep PowerPoint-native editing is needed, rebuild with editable text boxes after the final slide structure settles.
- The slide contact sheet had one layout fix pass: slide 03 was changed from tiny pills to larger cards before the final deck/PDF generation.
