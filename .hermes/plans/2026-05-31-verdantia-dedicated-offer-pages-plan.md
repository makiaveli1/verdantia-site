# Verdantia Dedicated Offer Pages Plan

> **Planning-only artifact. No implementation should begin until Gbemi approves this plan.**

**Date:** 2026-05-31  
**Repo:** `/home/likwid/projects/verdantia-site`  
**Current branch:** `main`  
**Goal:** Turn the crowded `/offers` page into a clear offer chooser and give each meaningful offer its own dedicated page with focused story, UI, assets, CTAs, SEO metadata, and verification gates.

---

## 0. Evidence gathered before planning

Inspected current project structure and rendered UI:

- `lib/site.ts` — existing offer ladder and enquiry types.
- `app/offers/page.tsx` — current long offer hub.
- `components/TeamOfferDeck.tsx` — interactive offer comparison deck.
- `app/offers/practical-ai-workshop/page.tsx` — existing dedicated workshop page.
- `app/learning/page.tsx` — individual/professional learning lane.
- `app/resources/page.tsx` — material/proof support route.
- `lib/metadata.ts`, `lib/schema.ts`, `app/sitemap.ts` — SEO/schema/sitemap system.
- Browser inspection of `/offers` and `/offers/practical-ai-workshop` on local dev server.
- Specialist planning lanes for commercial IA, visual design/assets, and engineering/QA.

Current observation:

- `/offers` is visually strong but too long for one decision page. It currently acts as chooser, sales page, comparison table, process explainer, side-route index, FAQ page, and CTA page.
- Only `Practical AI Workshop` has a dedicated detail page.
- Other core team offers mostly link directly to contact, which skips the persuasion/qualification step.
- The existing dedicated workshop page is the right commercial pattern, but its middle sections need stronger reusable card/layout styling when generalized.
- Existing repo has uncommitted/untracked work from prior inner-page/offers changes. Implementation must start with a careful state checkpoint, not blind edits.

---

## 1. Strategic decision

Yes: each major offer deserves its own dedicated page.

But `/offers` should not disappear. It should become the **hub / decision board**:

- It answers: **“Which route fits me?”**
- Dedicated offer pages answer: **“Should I buy this specific thing?”**

This avoids buyer confusion and makes the commercial ladder cleaner:

```txt
/offers                         → chooser / comparison hub
/offers/ai-team-briefing        → baseline leadership/team alignment
/offers/practical-ai-workshop   → flagship half-day team workshop
/offers/ai-adoption-day         → workflow mapping day
/offers/ai-adoption-sprint      → 2–4 week adoption support
/offers/ai-video-social-ads     → creative studio side offer, if retained
/learning                       → individual/professional labs, keep separate
/resources                      → proof/material preview support route
/contact                        → honest enquiry draft/contact flow
```

Important boundary:

- Team/adoption ladder remains the commercial spine.
- Individual learning remains under `/learning`, not as four extra `/offers/*` pages yet.
- AI video/social ads should be separated as a side offer if kept public, because it is not the same buyer job as team AI adoption.
- No fake proof, no named-client claims, no dashboards/robots/neon-AI theatre.

---

## 2. Information architecture

### Primary route map

| Route | Page role | Primary buyer question | Primary CTA |
|---|---|---|---|
| `/offers` | Offer chooser / decision hub | “Which Verdantia route fits?” | Find starting point / Use Pathfinder |
| `/offers/ai-team-briefing` | Lightest leadership/team alignment offer | “Where should we start?” | Request a briefing |
| `/offers/practical-ai-workshop` | Flagship team practice offer | “How should the team use AI safely?” | Request a workshop call |
| `/offers/ai-adoption-day` | Workflow mapping offer | “Which workflows should improve first?” | Request an adoption day |
| `/offers/ai-adoption-sprint` | Follow-through support offer | “How do we make adoption stick?” | Request a sprint discussion |
| `/offers/ai-video-social-ads` | Creative campaign concept/support side offer | “Can you shape sharper video ad concepts?” | Start a video ad brief |
| `/learning` | Individual/professional learning lane | “How do I build practical AI fluency?” | Request lab availability |

### Navigation rule

Do **not** add every offer page to the top nav. That creates nav soup.

Recommended nav:

```txt
Home | Offers | Learning | Resources | Company | Contact
```

Optional: keep “Workshop” temporarily only if the workshop is treated as the flagship campaign page. Long term, nested `/offers/*` pages should mark **Offers** active.

---

## 3. `/offers` hub page plan

### Job of the page

Help visitors choose the right starting point without reading five full sales pages.

### Story

1. **Hero — “Choose the support your work needs next.”**
   - Keep the current editorial feel.
   - Make it obvious this is a chooser, not a full catalogue dump.
   - CTAs:
     - `Find your starting point`
     - `Use the AI Pathfinder`
     - Secondary `Request a practical AI call`

2. **Starting point chooser**
   - Four buyer situations, not three:
     - Need leadership alignment? → AI Team Briefing
     - Team already experimenting? → Practical AI Workshop
     - Need workflows mapped? → AI Adoption Day
     - Need follow-through? → AI Adoption Sprint
   - Each card links to its dedicated page.

3. **Compact team ladder**
   - Keep an interactive/deck style, but the hub should not fully sell every offer.
   - Each card shows only:
     - offer name
     - buyer question
     - duration
     - price guide
     - outcome
     - `View details`
   - Deep details move to dedicated pages.

4. **Side routes**
   - Learning labs → `/learning`
   - AI video/social ads → `/offers/ai-video-social-ads`
   - Training provider partnerships → contact route unless it becomes its own commercial page.

5. **How Verdantia works**
   - Keep short:
     - Brief the context
     - Work on real material
     - Leave with reusable guidance
     - Choose the next move

6. **Materials/proof pointer**
   - Link to `/resources` instead of duplicating every artifact detail.

7. **Short FAQ**
   - “What if we are not sure which offer fits?”
   - “Can the training be tailored?”
   - “Do you provide automation?”
   - “Where do learning labs/video ads fit?”

8. **Final CTA**
   - `Request a practical AI call`
   - `Use the AI Pathfinder`

### UI layout

- Editorial wide hero with tactile decision-board image.
- Compact route-map/cards.
- Team ladder deck, not a giant full sales stack.
- Side-route cards lower down.
- Remove/reduce repeated language around “lightest useful” and “workflow/safe/practical” — use it once, then vary vocabulary.

### Asset

Existing `verdantia-offer-decision-board.webp` works. Optional v2 later:

**File:** `public/assets/verdantia-offers-decision-board-v2.webp`  
**Aspect:** 4:5 hero image  
**Prompt via Codex CLI imagegen only:**

> Premium editorial field-guide workbench for a practical AI consultancy offer decision board. Warm ivory paper surface, sage and evergreen folders, gold pins and thread forming abstract route lanes between blank cards, tactile layered paper artifacts, botanical field-guide mood, operating-system clarity, soft natural shadows, refined European studio lighting. No readable text, no logos, no dashboards, no robots, no screens.

---

## 4. Dedicated page shared template

Each offer page should follow a consistent section grammar while allowing page-specific content and visuals.

### Shared sections

1. **Offer hero**
   - Kicker
   - Big editorial title
   - One concise paragraph
   - Meta chips: duration, price, format, output
   - Primary CTA to contact with correct `enquiryType`
   - Secondary CTA to compare offers / resources / Pathfinder
   - Tactile artifact image

2. **Signals section**
   - “You probably need this if…”
   - 4–5 clear buyer signals.

3. **Session/workflow flow**
   - “What happens”
   - 3–5 numbered steps.
   - SVG route line / card sequence.

4. **Working material / exercises / inputs**
   - What is actually practised, mapped, reviewed, or created.

5. **Deliverables / leave-behinds**
   - Concrete outputs.
   - Artifact card grid.

6. **Fit / not-fit**
   - Practical boundary-setting without sounding defensive.

7. **Format, price, and scope**
   - Price guide from the shared data layer.
   - Typical path.
   - Scope caveats only where useful.

8. **Where this sits in the ladder**
   - Small related-offers strip with current stage highlighted.
   - Previous/next offer links.

9. **FAQ**
   - Visible FAQ matching JSON-LD.

10. **Final CTA**
   - Contact prefilled with correct enquiry type.
   - Secondary Pathfinder or adjacent route.

### DOM vs image rules

Must be DOM text:

- headings
- price
- duration
- offer names
- CTA text
- FAQ
- checklists
- deliverables
- route labels
- meaningful captions

Can be generated image:

- blank paper artifacts
- folders/cards/forms without readable text
- pins/thread/route lines
- texture and atmosphere
- abstract workbench compositions

Never generate/ship:

- fake dashboards
- fake charts
- platform logos
- robots/humanoid AI
- readable fake text
- chatbot/screens unless explicitly planned

---

## 5. Page-by-page commercial and UI plan

## 5.1 `/offers/ai-team-briefing`

### Page role

Lightest entry point for leaders or teams who need shared AI language before hands-on training, workflow changes, or automation discussions.

### Hero

- Kicker: `AI Team Briefing`
- Title: `Build shared AI language before changing the work.`
- Body: A 60–90 minute session to align leaders/teams on practical AI uses, risks, tool judgement, and the sensible next step.
- Meta chips:
  - `60–90 minutes`
  - `From €750`
  - `Remote or onsite`
  - `Baseline + Q&A`
- Primary CTA: `Request a briefing`
- Secondary CTA: `Compare team offers`

### Story sections

1. **You probably need this if**
   - Leaders are curious but unsure where AI fits.
   - People are asking what is safe to use.
   - AI is politically or operationally sensitive.
   - The team needs shared language before practice.

2. **What the briefing answers**
   - What AI can realistically help with.
   - What should not be pasted or automated.
   - Where human judgement matters.
   - Which use cases are worth exploring.
   - Whether the next move is workshop, adoption day, sprint, or nothing yet.

3. **Briefing flow**
   - Plain-English AI baseline.
   - Examples matched to the team’s work.
   - Risk, privacy, and review discussion.
   - Live Q&A.
   - Recommended next step.

4. **Leave-behinds**
   - Practical AI baseline note.
   - Tool/risk overview.
   - Q&A capture.
   - Recommended next-step route.

5. **Good fit / not fit**
   - Good fit: alignment needed before practice.
   - Not fit: team needs hands-on practice now → workshop.

6. **Format + price**
   - From €750 remote / from €950 onsite.

7. **Related route**
   - Current stage: Baseline.
   - Next: Practical AI Workshop.

### UI identity

“Briefing table” — concise leadership desk, agenda card, decision compass, small route cards.

### Assets

**Hero:** `public/assets/verdantia-offer-team-briefing-hero.webp`  
**Aspect:** 4:5  
**Prompt:**

> Premium editorial field-guide briefing table for a practical AI team alignment session. Warm ivory paper, sage folder, evergreen note cards, gold thread connecting three blank decision cards, brass paper clip, quiet leadership workshop mood, tactile studio photography, soft shadows, no readable text, no logos, no dashboards, no robots, no screens.

**Support crop:** `public/assets/verdantia-offer-team-briefing-agenda.webp`  
**Aspect:** 16:10  
**Prompt:**

> Wide editorial flat lay of a concise team briefing agenda as abstract blank paper artifacts. Warm ivory desk, sage and evergreen tabs, gold route line, layered blank cards, refined consultancy field-guide aesthetic, no readable text, no logos, no software UI, no robots.

---

## 5.2 `/offers/practical-ai-workshop`

### Page role

Flagship half-day workshop for teams already using AI informally and needing shared prompting, review habits, safer practice, and practical materials.

### Hero

Existing direction is right.

- Kicker: `Flagship team workshop`
- Title: `Turn informal AI use into shared team practice.`
- Meta:
  - `Half day`
  - `From €1,750`
  - `Remote or onsite`
  - `Leave-behind materials`
- Primary CTA: `Request a workshop call`
- Secondary CTA: `Preview sample materials`

### Story sections

Current sequence should stay:

1. Signals: AI use is happening, habits not shared.
2. Flow: baseline → prompt practice → output review → use-case capture.
3. Practice examples.
4. Leave-behinds.
5. Good fit / not fit.
6. Format and price.
7. Final CTA.

Add when implementing the shared route family:

- A “Where this sits in the ladder” strip.
- Crosslink: if leadership alignment is missing → briefing.
- Crosslink: if priority workflows are already visible → adoption day.
- Optional “sample exercise” DOM module showing prompt anatomy/review criteria.

### UI identity

“Workshop bench” — exercise cards, checklist sheets, prompt cards, output review cards.

### Assets

Existing `public/assets/verdantia-workshop-field-guide.webp` can remain.

Optional v2:

**Hero:** `public/assets/verdantia-offer-workshop-field-guide-v2.webp`  
**Aspect:** 4:5  
**Prompt:**

> Premium editorial field-guide kit for a practical AI workshop. Warm ivory paper surface, blank exercise cards, blank checklist sheets, sage tabs, evergreen folder, gold route thread connecting practice cards, tactile workshop materials, refined natural shadows, practical and calm, no readable text, no logos, no dashboards, no robots, no screens.

**Support crop:** `public/assets/verdantia-offer-workshop-practice-cards.webp`  
**Aspect:** 16:10  
**Prompt:**

> Wide flat lay of workshop practice materials: blank prompt cards, output-review sheets without readable text, sage and evergreen paper layers, gold pins and route line, premium editorial field-guide aesthetic, warm ivory background, no logos, no dashboards, no robots, no readable text.

---

## 5.3 `/offers/ai-adoption-day`

### Page role

Full-day working session to choose priority workflows and map where AI helps, where people review, and what reusable guidance the team needs.

### Hero

- Kicker: `AI Adoption Day`
- Title: `Map where AI actually belongs in the work.`
- Body: A full-day working session for teams ready to connect AI training to real workflows, review points, prompt patterns, and a practical adoption roadmap.
- Meta:
  - `Full day`
  - `From €3,000`
  - `Workflow mapping`
  - `Roadmap output`
- Primary CTA: `Request an adoption day`
- Secondary CTA: `Preview workflow resources`

### Story sections

1. **You probably need this if**
   - The team has moved past curiosity.
   - AI use exists but priority workflows are unclear.
   - Managers need review points and ownership.
   - Prompt examples need to become shared guidance.

2. **What gets mapped**
   - Repeated tasks.
   - Inputs/data.
   - AI role.
   - Human review point.
   - Risk level.
   - Owner.
   - Next action.

3. **Day agenda**
   - Current AI use and repeated-task discovery.
   - Priority workflow selection.
   - Prompt/review pattern design.
   - Guidance and roadmap.
   - Next-step decision.

4. **Example workflows**
   - Reporting.
   - Meeting follow-ups.
   - Customer/stakeholder research.
   - Training materials.
   - Internal communications.
   - Proposals/funding drafts.

5. **Leave-behinds**
   - Use-case map.
   - Starter prompt library.
   - Workflow/review notes.
   - Adoption roadmap.
   - Sprint/no-sprint recommendation.

6. **Good fit / not fit**
   - Good fit: ready to map real workflows.
   - Not fit: team still needs basic practice → workshop.

7. **Format + price**
   - Full day.
   - From €3,000–€3,500.

8. **Related route**
   - Current stage: Map.
   - Previous: Practical AI Workshop.
   - Next: AI Adoption Sprint.

### UI identity

“Workflow cartography” — route map, process cards, owner/review markers, roadmap board.

### Assets

**Hero:** `public/assets/verdantia-offer-adoption-day-map.webp`  
**Aspect:** 4:5  
**Prompt:**

> Premium editorial workflow cartography table for an AI adoption day. Warm ivory paper, sage workflow cards, evergreen folders, gold thread mapping a path between blank process cards, brass pins, tactile use-case map, operating-system clarity, refined field-guide aesthetic, soft natural studio shadows, no readable text, no logos, no dashboards, no robots, no screens.

**Support crop:** `public/assets/verdantia-offer-adoption-day-workflow-board.webp`  
**Aspect:** 16:10  
**Prompt:**

> Wide editorial flat lay of an abstract workflow mapping board. Blank paper process cards arranged in a route, sage tabs, evergreen review-point markers, gold line connecting inputs to human-review points, warm ivory background, premium consultancy field-guide style, no readable text, no dashboard UI, no logos, no robots.

---

## 5.4 `/offers/ai-adoption-sprint`

### Page role

Structured 2–4 week support to make adoption stick after the team has enough workflow clarity and needs materials, rhythm, follow-up, and blocker review.

### Hero

- Kicker: `AI Adoption Sprint`
- Title: `Turn AI practice into a working rhythm.`
- Body: Focused support to map priority work, train the team, build reusable workflow/prompt materials, and review blockers after the first session.
- Meta:
  - `2–4 weeks`
  - `From €5,500`
  - `Workflow/prompt pack`
  - `Follow-up support`
- Primary CTA: `Request a sprint discussion`
- Secondary CTA: `Start with an Adoption Day`

### Story sections

1. **You probably need this if**
   - A workshop created momentum but people need support applying it.
   - Workflows are visible but not embedded.
   - Managers need check-ins and materials.
   - The team needs an operating rhythm, not premature automation.

2. **Sprint promise**
   - Not “AI transformation.”
   - Not guaranteed productivity metrics.
   - A focused adoption rhythm: map, practise, document, review, support.

3. **Sprint phases**
   - Discovery and priority mapping.
   - Team training / guided practice.
   - Prompt/workflow pack creation.
   - Follow-up checkpoints and blocker review.

4. **Operating rhythm**
   - DOM timeline across 2–4 weeks.
   - Checkpoint cards.
   - Blocker/decision register.

5. **What gets produced**
   - Workflow/prompt pack.
   - Safe-use guidance.
   - Adoption roadmap.
   - Follow-up notes.
   - Team-specific examples.

6. **Roles and responsibilities**
   - Verdantia handles facilitation/materials/recommendations.
   - Client needs internal owner and access to real workflow context.

7. **Automation boundary**
   - Custom assistants/automation only after workflow, data, permissions, and review model are clear.

8. **Good fit / not fit**
   - Good fit: adoption is active and internally sponsored.
   - Not fit: no internal owner, no workflow access, or expectation of instant automation ROI.

9. **Format + price**
   - From €5,500.
   - Standard €7,500–€12,000 depending on scope.

10. **Related route**
   - Current stage: Support.
   - Previous: AI Adoption Day.

### UI identity

“Operating rhythm” — weekly cards, checkpoints, roadmap sheets, binder, phase timeline.

### Assets

**Hero:** `public/assets/verdantia-offer-adoption-sprint-rhythm.webp`  
**Aspect:** 4:5  
**Prompt:**

> Premium editorial operating rhythm workspace for an AI adoption sprint. Warm ivory paper surface, blank weekly checkpoint cards, sage and evergreen folders, gold thread connecting phases, brass pins, layered roadmap sheets, calm structured support mood, tactile field-guide consultancy aesthetic, no readable text, no logos, no dashboards, no robots, no screens.

**Support crop:** `public/assets/verdantia-offer-adoption-sprint-checkpoints.webp`  
**Aspect:** 16:10  
**Prompt:**

> Wide flat lay of abstract sprint checkpoint materials: blank phase cards, review markers, evergreen binder, sage tabs, gold route line, warm ivory background, premium editorial operating-system style, no readable text, no platform logos, no dashboards, no robots.

---

## 5.5 `/offers/ai-video-social-ads`

### Page role

Creative studio side offer for short-form video ad concepts, hooks, scripts, captions, storyboard prompts, and landing-page alignment.

### Important positioning boundary

This page must not imply:

- full paid-media management,
- guaranteed ad performance,
- full video production/shooting,
- platform partnership,
- AI adoption training.

It should sell concept/script/storyboard/creative direction support.

### Hero

- Kicker: `Creative studio`
- Title: `Shape sharper short-form video ad concepts.`
- Body: Help with campaign angles, hooks, scripts, captions, storyboard/prompt direction, and landing-page alignment before production or launch.
- Meta:
  - `Project-based`
  - `Priced after brief`
  - `Hooks/scripts`
  - `Storyboard prompts`
- Primary CTA: `Start a video ad brief`
- Secondary CTA: `Request a practical AI call`

### Story sections

1. **You probably need this if**
   - You need clearer campaign angles.
   - You have an offer but weak hooks/scripts.
   - You want short-form variants for social platforms.
   - Your landing page and ad message need alignment.

2. **Brief inputs**
   - Audience.
   - Offer.
   - Platform/channel.
   - Existing landing page.
   - Proof/source material.
   - Tone/brand constraints.
   - CTA.

3. **Creative pipeline**
   - Campaign angle map.
   - Hook families.
   - Script directions.
   - Caption variants.
   - Storyboard/prompt direction.
   - Landing-page alignment notes.

4. **Output stack**
   - Video angles.
   - Hooks/scripts.
   - Captions.
   - Storyboard prompts.
   - Landing-page alignment.

5. **Good fit / not fit**
   - Good fit: concept/script support before launch.
   - Not fit: buyer needs full production, media buying, or guaranteed metrics.

6. **Format + pricing**
   - Project-based.
   - Priced after brief.

7. **Final CTA**
   - `Start a video ad brief`.

### UI identity

“Creative storyboard bench” — blank storyboards, phone crop cards, caption strips without readable text, landing-page alignment route.

### Assets

**Hero:** `public/assets/verdantia-offer-video-social-ads-storyboard.webp`  
**Aspect:** 4:5  
**Prompt:**

> Premium editorial creative studio workbench for short-form video ad concept development. Warm ivory paper, blank storyboard frames, phone-shaped blank crop cards, sage and evergreen folders, gold thread aligning video concept cards to a blank landing-page sheet, tactile campaign planning artifacts, refined field-guide aesthetic, soft studio shadows, no readable text, no logos, no platform icons, no dashboards, no robots, no screens with UI.

**Support crop:** `public/assets/verdantia-offer-video-social-ads-concept-board.webp`  
**Aspect:** 16:10  
**Prompt:**

> Wide editorial flat lay of a social video concept board with blank storyboard cards, abstract caption strips without readable text, gold route line, sage tabs, evergreen creative folder, warm ivory paper surface, premium tactile campaign-planning aesthetic, no logos, no platform marks, no readable text, no fake analytics dashboard, no robots.

---

## 6. `/learning` side-lane plan

Keep `/learning` as the dedicated page for individual/professional labs.

Do **not** split into individual pages yet unless there is a real SEO/sales need.

Future optional subroutes:

```txt
/learning/ai-essentials-for-professionals
/learning/ai-workflow-studio
/learning/ai-workflow-clinic
```

But current priority should be the core team ladder. Too many pages at once will create maintenance drag and more copy to verify.

---

## 7. Visual system plan

### Shared aesthetic

“Premium editorial field guide + practical operating system.”

Use:

- warm ivory background,
- evergreen headings/actions,
- sage surfaces,
- muted gold route lines,
- paper texture,
- tactile cards/forms/maps,
- sparse botanical/field-guide hints.

Avoid:

- purple/neon AI gradients,
- generic SaaS dashboards,
- fake analytics,
- robots,
- stock-photo business people,
- generated readable text.

### Motion vocabulary

Use restrained, purposeful motion:

- Scroll-rise section reveals.
- SVG route lines draw once when visible.
- Offer-stage node highlights once on reveal.
- Artifact cards rise in a stagger.
- Hero image subtle scale/parallax only if it does not distract.
- Reduced-motion disables parallax/path-drawing.

### Reusable components to plan

- `OfferDetailPage`
- `OfferDetailHero` or enhanced `PageHero`
- `OfferSignalList`
- `OfferFlowSteps`
- `OfferDeliverablesGrid`
- `OfferFitMatrix`
- `OfferFormatPanel`
- `RelatedOfferStrip`
- `OfferFaqSection`
- `FinalOfferCta`

---

## 8. Data and engineering architecture

### Recommended data structure

Move or extend offer data into a stable dedicated model.

Preferred:

```txt
lib/offers.ts
```

Conceptual shape:

```ts
type OfferPage = {
  slug: string;
  path: `/offers/${string}`;
  title: string;
  shortTitle: string;
  level: string;
  enquiryType: typeof enquiryTypes[number];
  href: `/offers/${string}`;
  contactHref: string;
  price: string;
  priceDisplay: string;
  priceDetail: string;
  duration: string;
  buyerQuestion: string;
  bestWhen: string;
  leaveWith: string;
  summary: string;
  ctaLabel: string;
  seo: {
    title: string;
    description: string;
  };
  hero: {
    kicker: string;
    title: string;
    body: string;
    meta: readonly string[];
    asset: string;
  };
  signals: readonly string[];
  flow: readonly { title: string; copy: string }[];
  workExamples?: readonly string[];
  deliverables: readonly { title: string; copy: string }[];
  fit: readonly string[];
  notFit: readonly string[];
  format: {
    title: string;
    copy: string;
    steps?: readonly string[];
  };
  faqs: readonly { question: string; answer: string }[];
  related: readonly string[];
};
```

### Routing approach

Use a dynamic route:

```txt
app/offers/[slug]/page.tsx
```

Implement:

- `generateStaticParams()` from offer data.
- `generateMetadata()` from offer data.
- `notFound()` for unknown slugs.
- JSON-LD graph per page.

### Migration decision

Existing `app/offers/practical-ai-workshop/page.tsx` can either:

1. be migrated into `[slug]/page.tsx` and removed, or
2. remain as a static route while the other pages use shared components.

Recommendation: migrate to `[slug]` only if implementation can preserve the exact same URL and pass build/browser checks. The URL must remain `/offers/practical-ai-workshop`.

### Contact query rule

Every offer must have a `contactHref` generated from the exact `enquiryTypes` value.

Risk: `ContactForm` ignores query values not included in `enquiryTypes`.

Must verify:

```txt
/contact?enquiryType=AI%20Team%20Briefing
/contact?enquiryType=Practical%20AI%20Workshop
/contact?enquiryType=AI%20Adoption%20Day
/contact?enquiryType=AI%20Adoption%20Sprint
/contact?enquiryType=AI%20Video%20Creation%20%26%20Social%20Ads
```

---

## 9. SEO/schema/sitemap plan

Each offer page needs:

- unique title,
- unique meta description,
- canonical URL,
- OpenGraph/Twitter via `pageMetadata`,
- `WebPage` JSON-LD,
- `BreadcrumbList` JSON-LD,
- visible FAQ plus matching `FAQPage` JSON-LD,
- Service/Offer schema if existing helpers support it honestly.

Sitemap should be generated from offer data, not hardcoded manually.

Example desired sitemap entries:

```txt
/offers
/offers/ai-team-briefing
/offers/practical-ai-workshop
/offers/ai-adoption-day
/offers/ai-adoption-sprint
/offers/ai-video-social-ads
/learning
/resources
/contact
/company
```

---

## 10. Asset generation workflow

### Hard rule

Do **not** use Hermes built-in `image_generate` / FAL/fal.ai.

Use Codex CLI imagegen / GPT-image workflow only.

### Workflow

1. Generate into scratch, not directly into `public/`.
2. Inspect visually.
3. Reject anything with readable fake text, logos, dashboards, robots, or weird stock-photo vibes.
4. Convert/compress to `.webp`.
5. Copy approved assets into `public/assets/`.
6. Use fixed dimensions/aspect ratios in markup/CSS.
7. Lazy-load below-fold images.
8. Keep all meaningful copy in DOM.

### Global negative prompt

> no readable text, no fake words, no logos, no brand marks, no dashboards, no analytics UI, no robots, no humanoid AI, no chatbot screen, no platform icons, no computer UI, no cluttered corporate stock-photo style

### Asset list

| Page | Hero asset | Support asset |
|---|---|---|
| `/offers` | `verdantia-offers-decision-board-v2.webp` | optional none |
| `/offers/ai-team-briefing` | `verdantia-offer-team-briefing-hero.webp` | `verdantia-offer-team-briefing-agenda.webp` |
| `/offers/practical-ai-workshop` | `verdantia-offer-workshop-field-guide-v2.webp` optional | `verdantia-offer-workshop-practice-cards.webp` optional |
| `/offers/ai-adoption-day` | `verdantia-offer-adoption-day-map.webp` | `verdantia-offer-adoption-day-workflow-board.webp` |
| `/offers/ai-adoption-sprint` | `verdantia-offer-adoption-sprint-rhythm.webp` | `verdantia-offer-adoption-sprint-checkpoints.webp` |
| `/offers/ai-video-social-ads` | `verdantia-offer-video-social-ads-storyboard.webp` | `verdantia-offer-video-social-ads-concept-board.webp` |

---

## 11. Implementation task graph

Implementation should happen only after approval.

### Phase A — confirm and protect state

1. Confirm final page list and slugs.
2. Check current git status and decide how to handle existing uncommitted work.
3. Create a safety branch if implementation begins.

### Phase B — data architecture

4. Add/normalize `lib/offers.ts` or extend `lib/site.ts` with slug/path/contactHref/detail fields.
5. Make all offer CTAs consistent: detail URL vs contact URL.
6. Ensure every contact href uses an exact `enquiryTypes` value.

### Phase C — route/template architecture

7. Add `app/offers/[slug]/page.tsx`.
8. Add shared `OfferDetailPage` components.
9. Migrate or reuse existing workshop content without breaking `/offers/practical-ai-workshop`.
10. Add pages/data for team briefing, adoption day, adoption sprint, and video/social ads if approved.

### Phase D — hub cleanup

11. Refactor `/offers` into decision hub only.
12. Move deep offer detail out of hub and into detail pages.
13. Update `TeamOfferDeck`, homepage offer links, and related-offer strips.
14. Update navigation active state for nested `/offers/*`.

### Phase E — assets

15. Generate planned assets through Codex CLI imagegen only.
16. Inspect and reject bad generations.
17. Optimize/copy final `.webp` assets into `public/assets/`.
18. Wire images with dimensions/alt text/lazy loading.

### Phase F — SEO/schema/sitemap

19. Generate offer metadata from data.
20. Add/verify JSON-LD per offer page.
21. Generate sitemap entries from offer data.
22. Verify canonical URLs and OpenGraph assets.

### Phase G — QA and release hygiene

23. Run typecheck/lint/build.
24. Run route smoke tests.
25. Run browser checks on desktop/mobile.
26. Probe overflow, console errors, duplicate IDs, unnamed controls.
27. Verify contact prefill for every offer.
28. Verify reduced-motion does not hide content.
29. Scan rendered public copy for inside-baseball terms and fake-proof leakage.
30. Summarize changes and ask before commit/push/deploy if needed.

---

## 12. Kanban board plan

Create a dedicated Hermes Kanban board with blocked cards so nothing starts automatically before approval.

Board:

```txt
verdantia-offer-pages
```

Cards:

1. **Plan approval gate** — blocked pending Gbemi approval.
2. **State checkpoint + safety branch** — blocked by approval.
3. **Offer data model normalization** — blocked by approval.
4. **Dynamic offer detail route/template** — depends on data model.
5. **Dedicated offer content pages** — depends on route/template.
6. **Offers hub cleanup** — depends on detail pages.
7. **Codex CLI imagegen asset production** — depends on approved asset prompts.
8. **SEO/schema/sitemap integration** — depends on routes/data.
9. **Browser QA + responsive verification** — depends on implementation.
10. **Final review/commit/push gate** — depends on QA and explicit approval.

No worker should implement while cards are blocked.

---

## 13. Acceptance criteria

Planning acceptance:

- Dedicated route list is approved.
- Each page has a clear buyer job, story, CTA, UI identity, and asset plan.
- `/offers` role is reduced to chooser/comparison hub.
- Asset generation workflow respects Codex CLI imagegen preference, no FAL/Hermes imagegen.
- Implementation task graph and QA gates are clear.

Implementation acceptance later:

- All selected routes return 200.
- Unknown `/offers/not-real` returns 404 if dynamic route is used.
- Each offer page has unique metadata/canonical.
- Sitemap includes every selected offer page.
- Contact prefill works for every offer CTA.
- No horizontal overflow at 320/375/390/768/1024/1440 widths.
- No console errors on relevant routes.
- No duplicate IDs or unnamed interactive controls.
- Reduced-motion users still get all content.
- Public copy contains no internal strategy language or fake proof.
- `npm run lint`, `npm exec tsc -- --noEmit --incremental false`, `npm run build`, and `git diff --check` pass.

---

## 14. Recommended next decision

Approve or adjust these five dedicated offer pages:

```txt
/offers/ai-team-briefing
/offers/practical-ai-workshop
/offers/ai-adoption-day
/offers/ai-adoption-sprint
/offers/ai-video-social-ads
```

If approved, implementation should begin with a repo state checkpoint and blocked Kanban cards promoted only after the approval gate is cleared.
