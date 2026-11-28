# Wave 28 review: design-elite agents

## Scope and method

Read the complete text of all six requested Markdown files (byte lengths: Aaron 61,824; Joe 61,415; Marty 65,836; Paddy 71,315; Peter 64,890; Premium Design 58,006). Compared their scope and operative guidance with the current UXI skill and the directly relevant `visual-ui.md`, `visual-systems-and-engineering.md`, `brand-to-interface.md`, `interaction-and-states.md`, `evaluation-and-validation.md`, and `workflows/design-system.md` references.

This is a document-only review. No source, UXI skill, references, or inventory were edited. File names, persona/authority descriptions, source lists, capability declarations, claimed maturity, and “production ready” status are not evidence that a named person endorsed the material, that an agent executed a task, or that the described techniques were validated. Decisions below concern reference value only.

## Per-file decisions

### `agents/aaron-draplin.md`

**Evidence.** The file frames logo and identity work around rapid sketch iteration, simplification, monochrome and small-size legibility, lockup variants and application mockups. It explicitly labels “Coin Test” as a pedagogical systematization rather than Draplin's own term. Its 7-framework structure includes logo-specific craft and presentation; it also supplies absolute preferences (thick lines, badge, vintage Americana) and stylized first-person voice, with claims about client/authority and prescriptive values such as 0.5pt and 5–10% stroke ratios.

**Decision: useful narrow complement, not an interface-design authority.** The sequence of testing marks in plausible reproduction contexts and making variants for use can inform a brand-mark handoff or asset review. This complements UXI brand-to-interface handoff and visual review, which already require actual identity constraints, context, hierarchy and validation. Do not import thick strokes, badges, monochrome-first, “timelessness,” or its numerical prescriptions as universal product UI rules. Treat the coined “Coin Test” as this document's shorthand, not a quotation or established standard.

**Quality and limits.** Concrete process and test contexts are useful; the file distinguishes one coined term, which is good provenance practice. But numerous numeric thresholds, categorical claims and persona-based assertions have no traceable supporting evidence in the file. The rigid voice instructions and named-person imitation are not needed to convey the craft. Any useful material should be rewritten as neutral, contextual checks and tied to the actual identity brief. No endorsement or execution inferred.

### `agents/joe-mcnally.md`

**Evidence.** `whenToUse` and the principles make the domain explicit: photographic lighting; “Big Three” (direction, quality, color), one-light-first, layered lighting, speedlights and ambient integration. Seven operational frameworks culminate in lighting diagrams and setup diagnosis. Anti-patterns discuss evenly lighting a subject, eliminating shadows, or ignoring ambient light.

**Decision: out of UXI's core scope.** This concerns production photography, not digital interface hierarchy, interaction, component systems, or product usability. A photo/art-direction request might use it as an image-making source, but UXI's visual guidance can already assess the resulting image in interface context. There is no general-purpose interface design principle to add from the file.

**Quality and limits.** The lighting variables and diagram-oriented format are concrete within photography. The file presents named-person identity, assignments, statistics and recipes as authoritative, but its source references are not independently substantiated here; equipment guidance and exact setups require context and should not be treated as current universal advice. Keep any application explicitly scoped to image production. No endorsement or execution inferred.

### `agents/marty-neumeier.md`

**Evidence.** Nine frameworks cover differentiation/positioning, a 17-step “Zag” blueprint, brand gap, customer-centric transformation, design maturity, brand charisma, “onlyness,” commitment and naming. Principles include “Different > Better,” “Tribe over demographic,” and brand ownership by customers. Several frameworks include scoring/matrices and absolute formulations.

**Decision: useful upstream strategy prompts, already partly covered, not UXI doctrine.** The brand-to-interface workflow already asks for audience, positioning, evidence, identity constraints and translation into product decisions. The file may help structure a separate brand strategy conversation or surface questions about differentiation and intended experience before interface work. It adds no demonstrated UI pattern or usability evidence. Do not require its 17 steps, tribe framing, “onlyness” statement or scoring to design/review a product interface; treat them as optional hypotheses for brand strategy, then validate product decisions against users, tasks, evidence and constraints.

**Quality and limits.** The strategy-to-experience bridge is the strongest potential complement. Named frameworks are described at length, but source attribution/provenance and any validation basis for scores, criteria or outcome claims are not established by the document itself. “Influence score,” impact language and universal slogans are unsupported here. Avoid converting brand rhetoric into research findings or product requirements. No endorsement or execution inferred.

### `agents/paddy-galloway.md`

**Evidence.** The file focuses on YouTube/channel growth and packaging: thumbnails, titles, hooks, CTR, retention, audience/competitor analysis, A/B testing and visual attention. Frameworks repeatedly prescribe faces, contrast, curiosity gaps and performance analytics; commands and completion criteria concern thumbnail/channel outputs.

**Decision: out of UXI product-interface scope.** This is creator-content strategy and marketing-asset optimization. A thumbnail or campaign-art review is a possible adjacent visual task, but channel growth metrics and persuasion tactics are not general UX criteria. UXI visual UI already instructs reviewers to evaluate task hierarchy and actual content in context; there is no justified skill gap that merits adopting these formulas.

**Quality and limits.** A clearly scoped packaging workflow is recognizable, but specific CTR, retention, color, face-size or test prescriptions need source, channel baseline, audience, exposure/randomization conditions and outcome definitions. Performance correlations are not proof of causal improvement; the text does not establish them. Curiosity-gap or urgency tactics require ethical review and must not become deceptive/coercive UI. No endorsement or execution inferred.

### `agents/peter-mckinnon.md`

**Evidence.** The file addresses photo editing/color grading, vintage-film emulation, Lightroom presets and batch consistency, masking/local adjustments, before/after explanation and video thumbnails. Its anti-patterns warn against blindly applying one preset, over-saturation, crushed blacks and conspicuous vignettes.

**Decision: out of UXI's core scope, with limited asset-production adjacency.** These are photographic post-production techniques, not interface tokens or dark-theme rules. If the task includes choosing or producing imagery, storytelling and consistency can inform the asset brief; UXI's visual UI guidance then governs how imagery works alongside interface content. Do not transfer color-grading recipes, grain, lifted blacks, or preset workflow to interface surfaces.

**Quality and limits.** The warning that presets are starting points and imagery varies by lighting is a useful domain-specific caution. Exact slider values, “cinematic” looks, named-person routines and claimed audience/legacy are not evidence-backed standards in the file; assess against actual image, display, brand and content needs. No endorsement or execution inferred.

### `agents/premium-design.md`

**Evidence.** This is an opinionated HTML/CSS transformer and landing-page generator. It prescribes eight dark palettes, three effect tiers, glassmorphism/glow/gradients, large spacing, bento/proof-bar/quote patterns, and advanced cursor, parallax, reveal, grain and text animations. It claims to preserve content while allowing CSS/classes and sometimes JS, and extends into payload generation, transcription, Vercel deployment and WhatsApp notification. Its own constraints conflict: “only transform visuals” and never touch structure/scripts versus generation pipelines that produce pages and maximum-tier effects requiring JS. It says to always apply effects, default to Enhanced and never ask about effect choice, while elsewhere requiring explicit user template selection.

**Decision: do not adopt as UXI guidance; retain only as an example/template reference if a concrete landing-page task requests that aesthetic.** Current UXI already covers the legitimate shared concerns: contextual visual hierarchy, restrained emphasis, responsive behavior, real content, themes/states, reduced motion, accessibility and current product-system conventions. The file's fixed dark aesthetic and forced packages conflict with UXI's goal-first approach and can create needless motion/performance/accessibility costs. Some cautions (touch compatibility, preserve existing behavior, reduced-motion considerations) are already required by UXI; they are not new. Its deploy/notification capabilities are outside a design-analysis skill and cannot be inferred from a Markdown description.

**Quality and limits.** Includes actionable CSS samples but hard-codes tastes, prices/ratings, “premium” claims and output guarantees without evidence or a decision context. The stated success criteria (“100% passing,” impeccable hierarchy, tier ratings) are not operationally grounded; contrast, accessibility, responsiveness and task success need actual checks, not theme labels or checklist scores. Some advanced samples rely on `mousemove`, cursor changes, motion, or browser-specific mask behavior; require progressive enhancement, keyboard/touch alternatives, reduced-motion handling, tested performance and validation on the target project. The content-generation/deploy/notification pipeline also exceeds its own visual-only boundary. No endorsement or execution inferred.

## Cross-file disposition

- **No direct additions recommended to UXI skill/references from this batch.** UXI already has stronger contextual rules for hierarchy, real-content/reflow review, semantic tokens, interaction contracts, accessibility and evidence-labelled validation.
- **Possible bounded uses:** Draplin for identity asset reproduction checks; Neumeier for optional brand strategy prompts preceding brand-to-interface translation; Joe/Peter for image production; Paddy for thumbnail/creator marketing analysis; Premium Design for a requested dark marketing-page visual exploration. These are separate task contexts, not standing defaults.
- **Document-only limit:** I reviewed the supplied text against the local UXI documents, not the cited books/classes, original source materials, websites, example outputs, or any rendered interface. I did not verify empirical claims, attribution, production quality, or external operations. This report makes no implementation, endorsement, or execution claim.
