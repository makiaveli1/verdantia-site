# Verdantia flat/boxy story redesign plan

> Planning artifact only. Do not edit product code, commit, push, or deploy until Gbemi approves this direction.

Date checked: 2026-06-01 18:17 IST  
Repo: `/home/likwid/projects/verdantia-site`  
Branch observed: `verdantia-visual-redesign`  
Current request: replace the current round/bubbly editorial treatment with a flatter, boxier, more modern design inspired by Outskill, Air Center, ESPN F1 feature, Domitur, and Sinas — with animation that tells Verdantia's story rather than decorative motion.

## 0. Current repo/context audit

### Git state observed

Current branch:

```text
verdantia-visual-redesign
```

Recent commits:

```text
08bcb7a feat: complete Verdantia offer pages and responsive redesign
67cf8f3 feat: improve SEO metadata and structured data
06b41cf ci: use current GitHub action versions
103fc01 ci: add GitHub Actions checks
263908c docs: add website README and screenshots
59c9759 feat: add AI pathfinder and polish offers
e4b98aa feat: refine Verdantia offers and learning lane
065dcbd Polish Verdantia landing experience
```

Uncommitted product files currently exist. Do not assume a clean baseline:

```text
M README.md
M app/company/page.tsx
M app/globals.css
M app/offers/[slug]/page.tsx
M app/offers/page.tsx
M app/page.tsx
M components/EditorialImage.tsx
M components/HomeExperience.tsx
M components/OfferLadder.tsx
M components/PageHero.tsx
M lib/assets.ts
M lib/offers.contract.ts
M lib/site.ts
D public/assets/verdantia-hero-field-guide.png
?? docs/delivery/
?? public/assets/verdantia-generated-hero-canvas.webp
?? public/assets/verdantia-generated-method-map.webp
?? public/assets/verdantia-generated-workshop-materials.webp
```

Existing plan files:

```text
.hermes/plans/2026-05-25_051941-verdantia-frontend-polish-plan.md
.hermes/plans/2026-05-31-verdantia-dedicated-offer-pages-plan.md
.hermes/plans/2026-06-01_023300-verdantia-visual-redesign-plan.md
.hermes/plans/verdantia-inner-pages-ui-streamline-plan.md
```

Relevant dependencies already present:

```json
"@chenglou/pretext": "^0.0.7",
"next": "^16.2.6",
"react": "^19.2.6",
"react-dom": "^19.2.6"
```

Current local site was visible on `http://127.0.0.1:3000/`.

### What the current local homepage does well

- Commercial story is clear: practical AI training/adoption, not vague AI futurism.
- The content hierarchy is strong: problem -> method -> offers -> materials -> capabilities -> audiences -> founder -> CTA.
- Offer ladder is useful and detailed.
- The current `HomeExperience.tsx` already has a foundation for meaningful interaction:
  - `ScrollReveal`
  - `ReactiveArtifactField`
  - `HeroStudio`
  - `MethodPretext` canvas code
  - a three-state adoption canvas: visible -> structured -> enabled
- Accessibility structure is mostly sane: headings, regions, lists, aria labels, reduced-motion checks.

### What currently conflicts with the requested direction

The current site still feels too soft and storybook-like:

- Big serif headline creates a handcrafted/editorial warmth that reads more boutique than modern systems-training.
- Large rounded cards, pill buttons, soft glows, floating papers, and cream gradients push the site toward cozy/bubbly.
- Motion exists, but the visible page mostly reveals cards; it does not yet feel like a story unfolding through scroll.
- The hero stage is interesting but crowded/soft. It needs to become a precise system diagram, not a dreamy canvas.
- The offer cards are useful but too plush: large radius, pale cards, gentle spacing, and nested rounded panels.
- The site has many decorative route lines/paper cards. The new direction should make fewer visuals carry more meaning.

## 1. Reference-site extraction

## 1.1 Outskill

Observed qualities:

- Dark, high-contrast course-conversion site.
- Boxy cards with thin borders and rectangular image panels.
- Strong direct offer: one weekend, clear outcome, clear date/time/stat strip.
- Course content is structured as a schedule/timeline: left-side session list, right-side detailed session card.
- Social proof appears early with investor/brand rows.
- Alternates black and white sections for strong pacing.
- It has a practical learning-product feel, not just brand theatre.

Adapt for Verdantia:

- Use a stronger above-the-fold conversion strip: format, typical starting point, team leaves with.
- Make the offers and delivery materials feel like a product system: rectangular modules, schedule/timeline, crisp data rows.
- Use a dark hero or dark first two sections, but not the full bro-guru monochrome intensity.
- Use a sticky session/workflow timeline for the Verdantia method.

Reject:

- Overclaimy career-transformation language.
- Excessive influencer/social-proof posture.
- Too much black-and-white dystopian image treatment.
- “One weekend changes everything” drama. Verdantia should stay practical and credible.

## 1.2 Air Center

Observed qualities:

- Very flat, very architectural, mostly black/white.
- Huge negative space.
- Giant typography used as spatial objects, not just copy.
- Hero uses large 3D architectural form that shifts with scroll; navigation is sparse and rectangular.
- Smooth-scroll/locomotive-style feel; section progression is cinematic.
- Visual story is about ascent, premium quality, structure, location, status.

Adapt for Verdantia:

- Use a single large geometric “system object” as the hero/throughline: scattered cards become a mapped workflow grid.
- Use huge type sparingly as section anchors: SCATTERED, MAP, PRACTICE, ADOPT.
- Keep more white/cream negative space and flatter panels.
- Use sticky sections where one diagram changes state while copy advances.

Reject:

- Real-estate luxury emptiness.
- Tiny all-caps paragraphs with poor readability.
- Pure spectacle without enough practical detail.
- Heavy video/iframe dependency.

## 1.3 ESPN F1 feature

Observed qualities:

- Uses Skrollr/Waypoints-style scroll choreography.
- The article is built around a fixed/sticky world where the vehicle/technical object transforms across time.
- Narrative structure: hero -> context -> evolution -> specific technical changes -> future regulation changes.
- It uses diagrams, annotated cards, measurements, and timeline moments to make technical change understandable.
- The animation is not decoration; scroll reveals cause/effect.

Adapt for Verdantia:

- Build a Verdantia “AI adoption evolution” scrollytelling section:
  1. private prompts
  2. risky/unreviewed outputs
  3. mapped tasks and data boundaries
  4. prompt/review patterns
  5. repeatable team workflow
- Keep one sticky visual in view while copy cards advance.
- Animate state changes: messy tokens align into columns, risk gates appear, review checkpoints connect, reusable materials stack at the end.
- Use numbers/timeline labels to make progress concrete.

Reject:

- Sports/editorial cosplay.
- Overly long article pacing.
- Tiny decorative car-level detail. Verdantia needs business clarity.

## 1.4 Domitur

Observed qualities:

- Very soft luxury site with large whitespace and oversized typography.
- Smooth scroll experience; header/controls float/pin through sections.
- Story is a sequence of encounters/journeys, with a persistent CTA.
- Big section titles fade/slide through empty space, creating breathing room.

Adapt for Verdantia:

- Keep breathing room between story beats.
- Use a persistent but unobtrusive CTA on desktop: “Book fit call” / “Compare starting points”.
- Let section titles have room to land rather than stacking dense card grids everywhere.

Reject:

- Rounded pill-heavy luxury travel feel.
- Excessive blank lazy space.
- Soft beige-on-grey smoothness that weakens business urgency.

## 1.5 Sinas

Observed qualities:

- Dark, flat, technical, modern.
- Rectangular cards, code panels, terminal blocks, thin border system.
- Strong product/system grid: subsystems, config snippets, features, use cases.
- Minimal warm accent. Mostly black/white/grey with restrained gold/peach highlights.
- Animation/microinteraction is subtle: glowing hero, looping video/module, button text shifts.

Adapt for Verdantia:

- Replace plush cards with thin-bordered rectangular system panels.
- Use “materials as interface” visuals: workflow map, prompt library, review checklist, adoption roadmap as crisp document/code-like panes.
- Use a dark technical section for the method/story, with cream/gold highlights.
- Convert capability lists into system cards with consistent icons/labels.

Reject:

- Overly developer-product vibe.
- Too much code syntax unless used metaphorically for prompts/checklists.
- Ultra-dark whole-site treatment; Verdantia still needs trust/warmth for training buyers.

## 2. Corrected design direction

### Name the direction

Verdantia should become:

```text
Practical AI adoption, shown as a working system.
```

Visual keywords:

```text
flat / boxy / architectural / restrained / precise / useful / mapped / modern
```

Not:

```text
bubbly / whimsical / plush / decorative / cosy notebook / generic SaaS glow / luxury editorial cosplay
```

### Core visual system

- Radius: reduce global card radius from large soft corners to 4-10px.
- Borders: use thin 1px lines, inner grid lines, and section dividers.
- Shadows: remove most soft shadows. Use depth through layering, contrast, and borders.
- Colour: keep Verdantia evergreen/gold/ivory, but make the system sharper.
  - Dark evergreen / near-black for hero and method story.
  - Ivory/cream for readable buyer sections.
  - Gold as an annotation/accent, not glow soup.
  - Sage as muted status/system colour.
- Typography: reduce huge romantic serif dominance.
  - Use sans or tighter display face for hero/system labels.
  - Keep serif only as selective Verdantia warmth in section headings or brand moments.
- Layout: stronger grid columns, visible rules, editorial gutters, numbered panels.
- Imagery: fewer generated dreamy backdrops; more abstract system diagrams and document surfaces.

## 3. Homepage story architecture

The current section order is broadly right. The visual treatment needs replacing.

### Section 1 — Hero: “From scattered AI use to repeatable workflows”

Goal: instant clarity + modern system feel.

Layout:

- Full viewport-ish hero in dark evergreen/black.
- Left: concise headline, lede, two CTAs.
- Right: flat rectangular “Adoption OS” board.
- Bottom: thin stats/system strip, not rounded proof pills.

Animation/story:

- On load: scattered prompt cards/noisy tokens appear across the board.
- Over 4-6 seconds or with control states, they snap into a workflow grid:
  - Inputs
  - AI task
  - Review gate
  - Reusable output
  - Owner/next action
- The current `HeroStudio` can be kept but restyled hard: rectangular board, sharp cells, no paper-stack softness.

Copy treatment:

- Keep current promise, but make it punchier:
  - “Turn scattered AI use into safe, repeatable team workflows.”
  - “Training, practical materials, and adoption support for teams already experimenting with ChatGPT, Copilot, Claude, Gemini, and Perplexity.”

### Section 2 — Early proof strip

Goal: credible, not fake-logo theatre.

Current proof content can remain. Redesign as:

- 5 rectangular columns with thin dividers.
- No rounded panels.
- Label + one-sentence proof.
- Optional sticky top/bottom borders like a spec sheet.

### Section 3 — Problem: “Access is not adoption”

Goal: show the mess before the solution.

Layout:

- Cream/white section, strong grid.
- Left: large but tighter type.
- Right: three rectangular problem cards.
- Add a small “symptom list” system graphic: private prompts, unclear data, unreviewed output, no owner.

Animation:

- Cards enter sequentially as a diagnostic readout, not float-up magic.
- Lines connect symptoms to the method section below.

### Section 4 — Signature scroll story: “Private experiments -> shared practice”

This is the key correction.

Use ESPN/Air Center/Sinas inspiration without copying any of them.

Layout:

- Dark sticky scrollytelling section.
- Left or center: sticky workflow board/system diagram.
- Right or alternating: 5 scroll cards.
- Progress indicator: 01/05, thin vertical timeline.

Scroll beats:

1. `Curiosity` — private prompts, random tool use, no shared standard.
2. `Risk` — data boundaries and quality risks become visible.
3. `Map` — tasks, documents, decisions, review points are arranged.
4. `Practice` — prompt patterns and role examples attach to the map.
5. `Adopt` — reusable materials and follow-up rhythm lock in.

Visual state changes:

- Messy tokens align into columns.
- Red/gold risk gates appear before output cells.
- Human review node becomes explicit.
- Deliverable cards appear in a final stack.
- Progress line fills as the user scrolls.

Implementation note:

- Prefer CSS + React state driven by IntersectionObserver/scroll progress.
- Avoid heavy dependency unless necessary.
- Existing `ScrollReveal`, `ReactiveArtifactField`, and `HeroStudio` can be refactored.
- Existing `MethodPretext` has useful canvas mechanics but currently feels too soft/text-art. Either simplify it into a sharper grid canvas or remove it from the first pass.

Reduced motion:

- Show final static state with all five steps visible.
- Keep timeline and copy fully accessible in DOM.

### Section 5 — Offers: “Choose the right starting point”

Current offer ladder is content-rich but visually plush.

Redesign:

- Outskill/Sinas-style rectangular offer cards.
- 2x2 desktop grid; single column mobile.
- Each offer card has fixed fields:
  - Use when
  - Time
  - Price/from guide
  - Team leaves with
  - Next logical step
- Remove nested rounded boxes. Use table/spec-like rows.
- Highlight Practical AI Workshop with border weight/accent bar, not a giant soft callout.

### Section 6 — Materials: “What your team keeps using”

Goal: make the output tangible.

Layout:

- Cream section with flat document wall.
- Cards are rectangular artifacts, lightly tilted at most — no cute floating papers everywhere.
- Use labels like:
  - Readiness snapshot
  - Workshop agenda
  - Role prompts
  - Responsible-use checklist
  - Workflow map
  - Adoption roadmap

Animation:

- Cards assemble into a neat pack as scroll reaches the section.
- This tells the story: session -> reusable material -> team habit.

### Section 7 — Tools chosen by task

Keep. Make sharper.

- Use three/four rectangular capability panels.
- Add tool chips as command tags, not pill confetti.
- Tone: “tool-agnostic, task-led”.

### Section 8 — Who it helps / founder credibility

Keep content, simplify visuals.

- Audience stack as numbered rectangular rows with strong dividers.
- Founder card should feel like a professional profile/spec sheet, not a soft testimonial card.
- Make the founder presence direct and calm.

### Section 9 — Final CTA

- Dark box, but squared.
- No oversized rounded blob.
- CTA copy stays practical: “Book the right first step.”

## 4. Animation rules

Animation must answer: “what changed?”

Use motion for:

- scattered -> structured
- risky -> reviewed
- unclear -> mapped
- one-off -> reusable
- first session -> follow-up rhythm

Do not use motion for:

- random floaty decorations
- endless parallax just because
- abstract glows that do not explain the work
- heavy cinematic effects that slow the site

Motion specs:

- Primary scroll story: one significant scrollytelling section.
- Secondary motion: reveal rows/cards with crisp directional movement, max 300-500ms.
- Button hover: subtle border/accent/text shift.
- Board animation: transform/opacity/clip-path/SVG stroke-dashoffset where possible.
- Avoid layout thrash; use transform and opacity.
- Respect `prefers-reduced-motion`.

## 5. Implementation route

### Phase 0 — Protect current work

Before editing:

1. Show current `git status` to Gbemi.
2. Decide whether the current uncommitted visual redesign is kept as the working branch or checkpointed.
3. Do not overwrite product files blindly.

Recommended:

```bash
git status --short --branch
git diff --stat
```

If approved, either:

- commit/checkpoint current branch, or
- create a new branch from current work:

```bash
git switch -c verdantia-flat-box-story-redesign
```

Only do this after explicit approval.

### Phase 1 — Design tokens hardening

Files likely touched:

```text
app/globals.css
```

Actions:

- Introduce flat system tokens:
  - `--vd-radius-xs: 4px`
  - `--vd-radius-sm: 8px`
  - `--vd-radius-md: 12px`
  - `--vd-line: rgba(...)`
  - `--vd-panel-dark`
  - `--vd-panel-light`
- Reduce global rounded/pill usage.
- Replace broad shadows with borders and subtle inset lines.
- Add grid/rule utilities.

Verification:

```bash
npm run lint
npm run typecheck
npm run build
```

### Phase 2 — Hero hardening

Files likely touched:

```text
app/page.tsx
components/HomeExperience.tsx
app/globals.css
```

Actions:

- Refactor `HeroStudio` into a sharper board.
- Replace soft canvas/paper layers with rectangular cells and system routes.
- Keep interactive state controls but make them rectangular tabs.
- Make hero CTA and proof strip more direct.

Verification:

- Screenshot desktop/mobile.
- Keyboard focus through controls.
- Reduced-motion check.

### Phase 3 — Signature scrollytelling method section

Files likely touched:

```text
components/HomeExperience.tsx
app/page.tsx
app/globals.css
```

Actions:

- Build `AdoptionStoryScroll` component.
- Use IntersectionObserver/scroll progress to set active step.
- Sticky board updates across 5 steps.
- All copy remains in DOM.

Potential component shape:

```tsx
<AdoptionStoryScroll
  steps={[
    { key: 'curiosity', title: 'Private prompts', ... },
    { key: 'risk', title: 'Risk becomes visible', ... },
    { key: 'map', title: 'The work is mapped', ... },
    { key: 'practice', title: 'Practice becomes repeatable', ... },
    { key: 'adopt', title: 'The habit holds', ... },
  ]}
/>
```

Verification:

- Scroll on desktop and mobile.
- No hydration errors.
- No scroll jank obvious in browser.
- Reduced motion static fallback.

### Phase 4 — Offers and materials flattening

Files likely touched:

```text
components/OfferLadder.tsx
app/page.tsx
app/globals.css
```

Actions:

- Convert cards to spec-table style.
- Remove nested rounded panels.
- Highlight flagship offer using a left/top accent rule.
- Materials section becomes flat document system.

Verification:

- CTA links still correct.
- Content remains readable.
- Mobile cards are not cramped.

### Phase 5 — Inner-page alignment

Files likely touched:

```text
components/PageHero.tsx
app/offers/page.tsx
app/offers/[slug]/page.tsx
app/company/page.tsx
app/globals.css
```

Actions:

- Apply the same box/rule/token system to inner page heroes and offer pages.
- Avoid a homepage-only redesign that makes inner pages feel old.

Verification:

- `/offers`
- `/offers/practical-ai-workshop`
- `/learning`
- `/company`
- `/contact`

### Phase 6 — QA gate

Run:

```bash
npm run lint
npm run typecheck
npm run build
```

Browser checks:

- Desktop 1280px
- Laptop-ish 1024px
- Mobile 390px
- Keyboard nav
- Reduced motion
- Light/dark/system theme if still supported

Optional if Playwright is available:

- homepage screenshot diff
- no console errors
- link smoke test for primary CTAs

## 6. Acceptance criteria

The redesign is successful when:

- The site reads as a modern practical AI adoption/training system, not a cozy workshop brochure.
- Cards and sections are visibly flatter and boxier.
- The hero and method animation explain the business story.
- The motion has a clear transformation narrative: scattered -> mapped -> practiced -> adopted.
- The offer route remains commercially clear.
- Founder-led trust remains human, but not soft/bubbly.
- Mobile remains readable and not over-engineered.
- Lint, typecheck, and build pass.

## 7. Recommended next move

Do not start product edits immediately.

First decision needed from Gbemi:

```text
Do we checkpoint the current uncommitted visual-redesign branch, then implement this flat/boxy story direction on top of it?
```

My recommendation: checkpoint current state first. There is already substantial uncommitted work across homepage, offers, assets, and CSS. Then implement the new direction in a controlled branch/commit sequence:

1. tokens/layout hardening
2. hero board
3. scrollytelling method
4. offer/material flattening
5. inner-page alignment
6. QA/build
