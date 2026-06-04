# Practical AI at Work deck production notes

[DRAFT — INTERNAL]

Generated artifacts:

- `deck/practical-ai-at-work-deck.html`
- `deck/practical-ai-at-work-v0.2.pptx`
- `deck/practical-ai-at-work-v0.2.pdf`
- `deck/slide-images/slide-01.png` … `slide-16.png`
- `deck/slide-contact-sheet.png`
- `visual-assets/adoption-spine.svg`
- `visual-assets/prompt-frame.svg`
- `visual-assets/review-loop.svg`
- `visual-assets/generated/workshop-cover-field-guide.png`
- `visual-assets/generated/role-lane-practice-map.png`
- `visual-assets/generated/review-before-use-table.png`
- `visual-assets/generated/safe-data-boundaries.png`
- `printable/*.pdf`

## Design direction

Editorial field-guide style: warm ivory paper, evergreen ink, sage panels, restrained brass/gold route marks, no generic AI neon, no robot imagery.

## Why SVG first

For this first delivery deck, the most important assets are conceptual diagrams that need to be readable and controllable. SVG is better than raster generation for these because text, contrast, and export quality stay predictable.

Raster hero/section images were generated through Codex CLI built-in `image_gen`, then copied into `visual-assets/generated/`. Deterministic conceptual diagrams remain SVG because text and layout need to stay readable and editable.

## Next deck production pass

- Convert speaker notes into slide notes if building a PPTX.
- Add 1–2 client-specific examples after customisation brief is filled.
- Add role-lane appendix slides only for selected lanes.
- Export PDF after every visual edit using `scripts_generate_delivery_assets.py`; the current `v0.2` PDF was generated from controlled 1920×1080 slide images and verified as 16 pages.
