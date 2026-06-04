# Verdantia Visual Redesign Plan

> **For Hermes:** Planning only. Do not implement until Gbemi approves the board below. If approved, use `subagent-driven-development` task-by-task with verification gates after each phase.

**Goal:** Redesign Verdantia’s visual presentation into a minimal, elegant, credible AI training/adoption site with a disciplined image system and one signature motion idea: scattered AI usage becoming structured practice.

**Architecture:** Keep Verdantia’s existing Next.js App Router structure and data-driven offer model. Stabilize assets/design tokens first, then reshape homepage/offer sections, then add controlled motion and visual QA. Use functional training artifacts over decorative image grids.

**Tech Stack:** Next.js 16, React 19, TypeScript, CSS in `app/globals.css`, Next/Image, existing components under `components/`, central site data in `lib/site.ts`.

---

## 0. Evidence-backed state audit

Fresh state checked before writing this plan:

- Current repo: `/home/likwid/projects/verdantia-site`
- Branch: `verdantia-dedicated-offer-pages`
- Working tree: already dirty before this plan; many modified tracked files and untracked route/assets/content files.
- Read-only verification reported by Forge lane:
  - `npm run lint` passed
  - `npx tsc --noEmit --incremental false` passed
- This plan is the only intended file write from this planning pass.

Important implementation risks from repo inspection:

- `app/globals.css` is large: roughly 11k+ lines. Casual additions will become sludge fast.
- `components/HomeExperience.tsx` is already large and motion-heavy. Treat it carefully.
- `lib/site.ts` drives offer data, CTAs, enquiry types, sitemap/schema surfaces; changes have broad blast radius.
- Current WebP offer assets are mostly landscape-ish, while earlier notes mention 4:5 assets. Decide before regenerating/cropping.
- `public/assets/verdantia-hero-field-guide.png` is large, about 2.4MB; likely performance target.
- No package lockfile was found by Forge lane.
- No Playwright/axe-style browser test tooling currently declared.
- `test.png` is untracked scratch-looking material; do not remove without approval.

---

## 1. Design direction

Verdantia should feel like:

> A calm, premium learning environment where scattered AI confusion becomes structured team capability.

Not:

- neon AI startup
- generic SaaS feature wall
- creator-course hype machine
- image-confetti mosaic
- fake enterprise dashboard theatre

The reference mix should be:

- **Reforge / DeepLearning.AI** for credible education structure.
- **Section AI** for enterprise AI adoption framing, proof placement, before/after outcomes.
- **Maven** for crisp course/workshop metadata and instructor authority.
- **Air Center / Floema** for spacious editorial elegance.
- **Clay** for polished B2B cards and buyer-facing use-case clarity.
- **Krea** only for controlled creative energy, not image density.
- **Sidewave/Awwwards** only for motion craft discipline, not hostile navigation or illegibility.
- **Outskill** for curriculum tangibility and tool visibility, not career-transformation hype.

---

## 2. Reference pattern extraction

### Outskill — adapt / reject

**Adapt**

- Clear programme ladder.
- Event/training metadata near CTA: date/duration/format/session shape.
- Curriculum cards that make delivery tangible.
- Tool visibility: ChatGPT, Claude, Gemini, Microsoft Copilot, NotebookLM, Make/Zapier only when automation is in scope.
- Continuity: follow-up clinics, blocker review, materials, office-hours style support where real.

**Reject**

- “Transform your career in one weekend” style hype.
- Giant learner/country/rating claims unless supportable.
- Influencer/social-proof theatre.
- Neon black-cave aesthetic as wholesale brand direction.
- Repetitive testimonials/community padding.

### Section AI — adapt / reject

**Adapt**

- Enterprise adoption opening: “You bought AI. That was the easy part.” The Verdantia version should name the same gap: tool access is not adoption.
- Proof card near top with before/after outcome language.
- Paper/collage artifact system: plans, roadmaps, checklists, quote cards.
- Service cards around transformation planning, leadership coaching, workflow automation.
- Tabs/pills for adoption capabilities: track usage, measure fitness, insights, roadmap. Verdantia can translate these into workshop/adoption outputs.

**Reject**

- Chatbot overlay dominating the experience.
- Overstating platform/product capability if Verdantia is selling training/advisory first.
- Fake or unapproved logos/proof.
- Paper collage becoming messy decoration.

### Maven — adapt / reject

**Adapt**

- Three clear learning formats: cohort/course, 1-day workshop, free lesson. Verdantia can map to: Team Briefing, Workshop, Adoption Sprint.
- Course metadata discipline: duration, start timing, instructor, format.
- Instructor/founder authority section.
- Dense list/card layout as inspiration for an offer/resources index, not the homepage hero.

**Reject**

- Marketplace density for a small founder-led site.
- Too many categories.
- Trend/ranking mechanics.
- Making Verdantia feel like a public course catalogue when the front door is B2B team adoption.

### Air Center / Floema / Sidewave

**Adapt**

- Generous editorial space.
- Strong typography and confident white/cream/black surfaces.
- Premium transitions and subtle scroll rhythm.
- Minimal line/grid systems.
- Large single visual moments instead of many competing images.

**Reject**

- Real-estate/luxury ambiguity.
- Excessive empty space hiding the offer.
- Sidewave-style illegibility, scrambled text, scroll hijacking, experimental navigation.
- Motion that fails accessibility or performance.

### Krea / Clay

**Adapt**

- Krea: controlled image craft and visual polish for one or two atmospheric assets.
- Clay: clean B2B use-case cards, modular proof, outcome-led structure.

**Reject**

- Krea-style image mosaic/image confetti.
- Clay-style SaaS feature wall if it pulls Verdantia away from training/adoption.

---

## 3. Proposed homepage story

### Section 1 — Hero: clear training/adoption promise

**Purpose:** Explain Verdantia in three seconds.

**Recommended copy direction:**

- Eyebrow: `Dublin + remote · Practical AI training for teams`
- Headline: `Turn scattered AI use into safe, repeatable team workflows.`
- Subhead: `Verdantia helps teams learn when to use AI, how to use it well, and how to turn promising experiments into practical working habits.`
- Primary CTA: `Book an AI adoption call`
- Secondary CTA: `View workshops`

**Visual:** signature v-carpet/scattered-to-structured field, quiet and low contrast. It starts loose, then resolves into a Verdantia V / route / curriculum pathway.

**No:** full hero video, robot/brain/circuit visuals, collage grid, fake dashboard.

### Section 2 — Proof strip

**Purpose:** Credibility close to the buying decision.

Use truthful text proof. Do not use logos unless permission is confirmed.

Potential language:

> Founder-led AI and Microsoft Copilot training delivered for workplace teams, including NTMA and Clearstream contexts.

If that is too specific for public use, soften:

> Practical AI and Copilot training experience across public-sector, financial-services, and professional-team contexts.

### Section 3 — The problem

**Purpose:** Name the adoption gap.

Three editorial cards:

1. `Access is not adoption.` Teams have tools but uneven confidence.
2. `Prompts are not process.` People need repeatable workflows and review habits.
3. `Automation comes after judgement.` First map the work, risks, and outcomes.

### Section 4 — Method: scattered → structured

**Purpose:** Make Verdantia’s process visible.

Five steps:

1. Understand the team’s work.
2. Build shared AI literacy.
3. Practice on real tasks.
4. Map repeatable workflows.
5. Review, refine, and support adoption.

This is the best place to reuse the v-carpet motif in miniature.

### Section 5 — Offer ladder

**Purpose:** Show the lightest useful starting point and the deeper path.

Recommended cards:

1. **AI Team Briefing** — 60–90 min orientation for leaders/teams.
2. **Practical AI Workshop** — half-day/full-day hands-on training.
3. **AI Adoption Day** — map priority workflows and team use cases.
4. **AI Adoption Sprint** — multi-week support to turn use cases into working habits.
5. **AI Video + Social Ads** — keep separate/specialist, not the core B2B adoption story unless strategically wanted.

Each card should include:

- duration
- best for
- what happens in the room
- what participants practise
- what the team leaves with
- next logical step

### Section 6 — Practical outputs / artifacts

**Purpose:** Prove the work is hands-on.

Show tactile artifact cards:

- AI readiness snapshot
- workshop agenda
- role-based prompt examples
- safe-use checklist
- workflow map
- adoption roadmap
- follow-up recommendations

Keep all real copy in DOM. Image/card visuals should not carry essential text.

### Section 7 — Tools chosen by task

**Purpose:** Show currency without tool-chasing.

Grid/chips:

- Microsoft Copilot
- ChatGPT
- Claude
- Gemini
- Perplexity
- NotebookLM
- Make/Zapier only when automation is actually in scope
- “and whatever your team already uses”

Frame:

> Tools come after the work, risk, and review model are clear.

### Section 8 — Founder credibility

**Purpose:** Human trust.

Use a founder portrait if available and strong enough. If not, use an editorial quote/letter block.

Avoid “guru” styling. Keep it practical and calm.

### Section 9 — Final CTA

**Purpose:** Convert without hype.

Return to the resolved/ordered visual motif.

CTA language:

- `Book an AI adoption call`
- `Send a useful team brief`

---

## 4. Asset strategy

### Asset principles

1. Use fewer, better visuals.
2. Functional artifacts beat decorative AI imagery.
3. Real founder/workshop photography beats synthetic people.
4. Generated images must be quiet support, not credibility objects.
5. No essential text baked into images.
6. Avoid fal.ai imagegen. Use Codex CLI imagegen / GPT-image tooling only if new image generation is needed.
7. If video is useful, prefer lightweight Hyperframes/HTML/SVG motion over heavy autoplay video.

### Recommended asset families

#### A. Signature motion asset

- `v-carpet`: scattered tool/prompt/risk/workflow points align into a structured path.
- Implement as CSS/SVG/canvas only if it remains decorative and has a static reduced-motion fallback.
- Final frame should be visually meaningful without animation.

#### B. Training artifact visuals

- Workshop field guide
- Roadmap card
- Use-case map
- Checklist sheet
- Prompt practice cards
- Manager review card

These can be designed as DOM cards first; images only if they add materiality.

#### C. Founder / trust visual

- Real portrait or working-session photo preferred.
- If unavailable, use a quote card plus signature-like text treatment.

#### D. Offer hero/support images

- Decide whether current landscape WebPs are final.
- If portrait/4:5 crops are required, regenerate/crop intentionally.
- Maintain an asset manifest: route → asset → dimensions → crop → alt → priority/lazy.

### Do not use

- fake classrooms
- fake diverse corporate team stock/generation
- glowing robot/brain/circuit imagery
- huge image mosaics
- screenshots of nonexistent dashboards
- generated readable microtext

---

## 5. Motion / video strategy

### Motion vocabulary

Only use these:

1. **Scatter-to-structure:** v-carpet route alignment.
2. **Paper/artifact reveal:** cards settle into place.
3. **Route drawing:** thin SVG line reveals workflow path.
4. **Subtle hover states:** cards reveal example output/fit.
5. **Optional short Hyperframes piece:** 8–15 second loop showing scattered AI use becoming a structured adoption path.

### Hyperframes/video use

Allowed if:

- it is lightweight
- not autoplay-with-sound
- not needed to understand the offer
- has poster/static fallback
- respects reduced motion
- compresses cleanly

Good use:

- a small “method film” embedded below the hero or in the method section.

Bad use:

- full-screen cinematic intro that delays the CTA.

### Accessibility guardrails

- `prefers-reduced-motion` shows the final static arrangement.
- Critical copy remains DOM text.
- Canvas/SVG motion is `aria-hidden` if decorative.
- No scroll hijacking.
- No content hidden waiting for animation.

---

## 6. Gated implementation board for approval

### Gate 0 — Protect current state

**Status:** Pending approval.

**Objective:** Confirm the dirty branch is the accepted baseline before any redesign work.

**Tasks:**

- Run `git status --short --branch` and `git diff --stat`.
- Confirm whether existing dirty changes are to be kept as baseline.
- Decide what to do with `test.png`.
- Do not commit/push unless explicitly asked.

**Verification:**

```bash
git status --short --branch
git diff --stat
npm run lint
npm run typecheck
```

**Approval gate:** Gbemi confirms baseline/scope.

---

### Gate 1 — Asset manifest and image decision

**Objective:** Lock the image system before layout work.

**Likely files:**

- `public/assets/*`
- `components/PageHero.tsx`
- possible new `lib/assets.ts`
- possible new `components/EditorialImage.tsx`

**Tasks:**

- Inventory current assets, sizes, dimensions.
- Decide: keep current landscape WebPs or create portrait/4:5 crops.
- Replace/compress oversized `verdantia-hero-field-guide.png` if it remains used.
- Create an asset manifest with route, alt, priority/lazy, crop, and intended use.
- Define alt policy: decorative vs informative.

**Verification:**

```bash
file public/assets/*
du -h public/assets/* | sort -h
npm run lint
npm run typecheck
```

**Stop/go:** Do not regenerate assets until approved. If generation is needed, use Codex CLI imagegen / GPT-image tooling, not fal.ai.

---

### Gate 2 — Design tokens and CSS containment

**Objective:** Stabilize visual foundations without making `globals.css` worse.

**Likely files:**

- `app/globals.css`
- `components/ButtonLink.tsx`
- `components/PageHero.tsx`
- `components/SiteHeader.tsx`

**Tasks:**

- Add/organize tokens for colors, surfaces, shadows, radius, spacing, typography, and motion.
- Create section comments and isolate redesign CSS.
- Avoid one-off values where tokens exist.
- Keep dark/light theme compatibility.

**Verification:**

```bash
npm run lint
npm run typecheck
npm run build
```

**Risk:** High, because `globals.css` is already huge.

---

### Gate 3 — Editorial image / artifact component

**Objective:** Centralize card/image behavior.

**Likely files:**

- new `components/EditorialImage.tsx` or similar
- `components/PageHero.tsx`
- `app/page.tsx`
- `app/offers/page.tsx`
- `app/company/page.tsx`

**Tasks:**

- Create reusable editorial visual wrapper if needed.
- Support decorative mode (`alt=""`, `aria-hidden`) and informative mode.
- Standardize aspect ratio, `sizes`, priority/lazy behavior.
- Use it only where it reduces complexity.

**Verification:**

```bash
npm run lint
npm run typecheck
npm run build
```

**Browser gate:** desktop/mobile crop checks.

---

### Gate 4 — Homepage redesign

**Objective:** Apply the minimal/elegant story while preserving conversion clarity.

**Likely files:**

- `app/page.tsx`
- `components/HomeExperience.tsx`
- `components/OfferLadder.tsx`
- `app/globals.css`
- `lib/site.ts`

**Tasks:**

- Rewrite hero around training/adoption clarity.
- Add proof strip close to hero.
- Add problem → method → offer ladder → artifacts → tools → founder → CTA rhythm.
- Reduce image density.
- Preserve one signature motion motif only.
- Keep content honest: no fake metrics, logos, testimonials, or client scale.

**Verification:**

```bash
npm run lint
npm run typecheck
npm run build
```

**Browser gate:** check `/` at 320, 375, 768, 1024, 1440 widths; inspect no console errors/hydration warnings.

---

### Gate 5 — Offers and detail-page alignment

**Objective:** Make offer pages feel like a coherent product ladder.

**Likely files:**

- `app/offers/page.tsx`
- `app/offers/[slug]/page.tsx`
- `components/TeamOfferDeck.tsx`
- `components/OfferLadder.tsx`
- `lib/site.ts`
- `lib/offers.contract.ts`

**Tasks:**

- Ensure every offer has duration, best-fit, in-room activities, practice, leave-behinds, next step.
- Keep `/offers` as a decision board, not a sales dump.
- Keep offer detail pages data-driven.
- Align visible FAQ with schema FAQ if schema exists.
- Preserve contact query prefill.

**Verification:**

```bash
npm run lint
npm run typecheck
npm run build
```

Route smoke list:

```txt
/offers
/offers/ai-team-briefing
/offers/practical-ai-workshop
/offers/ai-adoption-day
/offers/ai-adoption-sprint
/offers/ai-video-social-ads
```

---

### Gate 6 — Motion / Hyperframes optional pass

**Objective:** Add life without clutter.

**Likely files:**

- `components/HomeExperience.tsx`
- `app/globals.css`
- optional `components/VCarpet.tsx`
- optional Hyperframes artifact under an approved assets path

**Tasks:**

- Implement or refine v-carpet as CSS/SVG/canvas.
- Add static reduced-motion fallback.
- If using Hyperframes, create a small loop/poster that demonstrates the method.
- Keep CTA immediately accessible.
- No scroll hijacking.

**Verification:**

```bash
npm run lint
npm run typecheck
npm run build
```

Browser gates:

- normal motion
- reduced motion
- no-JS fallback if feasible
- mobile performance/visual clutter

---

### Gate 7 — Accessibility and UX QA

**Objective:** Prove the redesigned experience is usable.

**Focus:**

- header/mobile nav
- homepage CTAs
- offer cards
- Pathfinder
- contact form
- motion/reduced-motion

**Checks:**

- keyboard navigation
- visible focus
- no duplicate IDs
- no unnamed buttons/links
- mobile menu inert/hidden behavior
- no horizontal overflow
- sufficient contrast
- contact form status announced
- reduced-motion does not hide content

**Verification:**

Use browser probes plus manual visual review. If approved later, consider adding Playwright/axe tooling as its own task.

---

### Gate 8 — SEO/schema/sitemap/contact integration

**Objective:** Preserve discoverability and structured data.

**Likely files:**

- `lib/metadata.ts`
- `lib/schema.ts`
- `lib/site.ts`
- `app/sitemap.ts`
- `app/offers/[slug]/page.tsx`
- `components/ContactForm.tsx`

**Tasks:**

- Unique metadata per page.
- Correct OG image references and dimensions.
- Offer pages included in sitemap.
- Unknown offer slug returns 404.
- Contact prefill matches `enquiryTypes` exactly.
- FAQ schema matches visible FAQ.

**Verification:**

```bash
npm run build
npm run start
# then smoke key URLs in browser/curl
```

---

### Gate 9 — Final verification / release hygiene

**Objective:** Do not call the redesign complete without real evidence.

Minimum command gate:

```bash
git status --short --branch
npm run lint
npm run typecheck
npm run build
```

Browser gate:

- `/`
- `/offers`
- all offer detail pages
- `/resources`
- `/pathfinder`
- `/learning`
- `/company`
- `/contact`
- `/sitemap.xml`
- unknown offer slug

Manual visual gates:

- desktop and mobile screenshots
- no broken images
- no horizontal overflow
- no console errors
- no fake proof
- no image overload
- reduced-motion works
- primary CTA obvious above fold

---

## 7. Approval questions

Before implementation, decide:

1. Is the current dirty branch the baseline for redesign work?
2. Should the homepage remain mostly light/cream, or use a darker Maven/Outskill-style hero band?
3. Do we publicly name NTMA/Clearstream, anonymize by sector, or avoid client references until permission is confirmed?
4. Do we keep current landscape assets, regenerate/crop 4:5 assets, or shift to mostly DOM artifact cards?
5. Should Hyperframes/video be included in phase one, or kept as a polish phase after layout approval?
6. Is AI Video + Social Ads core enough for homepage offer ladder, or should it stay secondary/specialist?

---

## 8. Recommended approval path

Approve only Gates 0–4 first:

1. protect branch/current work
2. lock asset/image strategy
3. stabilize tokens/CSS containment
4. implement homepage story

Then review screenshots before Gates 5–9. The fastest way to make this worse is to redesign every route and add motion before the homepage direction is approved. Elegant sites die from “while we’re here” disease. Horrible way to go.
