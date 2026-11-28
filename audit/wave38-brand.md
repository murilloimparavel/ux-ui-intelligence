# Wave 38 brand squad review

## Scope and method

Reviewed exactly these eight complete files from the pinned snapshot `work/aiox-source/squads-filtered/brand-squad-sav/`: `docs/swipe-file-guide.md`, `docs/template-usage-guide.md`, `docs/workflow-guide.md`, and `lib/components/{archetype-component,boilerplate-component,brand-essence-component,brand-mantra-component,brand-promise-component}.md`. Compared them with the current UXI skill and the relevant `references/workflows/brand-to-interface.md`, `references/workflows/design-system.md`, and `references/foundations/visual-systems-and-engineering.md`. Content review only. Templates and archetypes are treated as examples for a particular branding practice, not universal or approved rules. No source, skill, or inventory edits were made.

## Per-file findings

### `docs/swipe-file-guide.md`

- **Evidence:** Defines swipe files as curated real-world branding examples “never for direct copying”; organizes examples by identity systems, brand books, positioning, naming, experiences, manifestos, campaigns and taglines. Its process recommends analyzing why examples work, extracting principles, benchmarking 5–8 examples, citing original brands and diversifying geography.
- **Decision:** No UXI addition. The transfer-safe principle is useful in spirit, but the document concerns brand inspiration and competitive benchmarking, not interface pattern evidence.
- **Comparison:** More concrete about categorizing inspiration and attribution. UXI `design-system.md` instead requires observed patterns to be linked to actual screens, routes, source or artifacts, with status and evidence; it distinguishes observation from proposal and cautions against treating counts as proof. A brand swipe file cannot establish that a pattern fits a user task or is usable/accessibile.
- **Genuine UXI-scope addition:** None. UXI already has stronger evidence traceability and warns against silently making inferred patterns canonical.

### `docs/template-usage-guide.md`

- **Evidence:** Gives steps to select a squad template, replace bracketed fields, remove optional sections, adapt sections, validate against a checklist, request review from another agent, cite sources, version and store outputs. It also says “always start from a template” and “maintain the format.”
- **Decision:** No direct addition. Do not import the universal template-first or format-preservation rules into UXI.
- **Comparison:** Useful procedural instructions for using that squad's templates. UXI `design-system.md` says to create only documentation needed for the selected tranche, use existing repository documentation conventions, and choose an adequate format; it explicitly avoids requiring catalogs or dedicated docs pages. UXI is more careful about separating proposed from implemented and validated states; a checklist or peer review alone does not prove user validation or conformance.
- **Genuine UXI-scope addition:** None. Existing proportional-artifact and claim-specific validation guidance cover the relevant concern.

### `docs/workflow-guide.md`

- **Evidence:** Enumerates five brand workflows (discovery, strategy, naming, identity development, launch), each with inputs, sequential stages, output and leader. It requires quality gates, stakeholder approval at workflow end, documentation at each stage, and documentation when stepping backward.
- **Decision:** No UXI addition. These workflows and role assignments are Brand Squad operating conventions and should not become mandatory UX/UI process.
- **Comparison:** More explicit about a brand project sequence and role ownership. UXI routes by task and scope, allows the smallest useful stage set, distinguishes observed/proposed/implemented/validated work, and scales governance to consequence. The source's requirement that every stage finish before the next and stakeholder approval at each workflow end may be inappropriate for iterative product design; UXI does not prescribe this sequence.
- **Genuine UXI-scope addition:** None. UXI already covers scoped handoffs and evidence-linked workflow outcomes.

### `lib/components/archetype-component.md`

- **Evidence:** Provides primary/secondary Jungian archetypes, motivations, fears, voice, behavior and keywords; prescribes a 70/30 primary-secondary communication ratio, says not to change an archetype, and offers a fixed set of 12 archetypes and “common” combinations.
- **Decision:** No UXI addition. Do not treat the taxonomy, ratio, or permanence rule as a universal model or as evidence of user needs.
- **Comparison:** More specific as a brand-personality worksheet. UXI `brand-to-interface.md` says personality and aspirational vision can inform design but do not prove current product capability, user need or usability. UXI also requires concrete interface expression and substantiation of product claims; this component offers no validation method for its fixed proportions or categories.
- **Genuine UXI-scope addition:** None. The existing distinction between identity input and product evidence addresses the relevant risk.

### `lib/components/boilerplate-component.md`

- **Evidence:** Defines a four-sentence institutional paragraph (definition/audience, mission, credibility proof, additional info), asks for micro/standard/expanded variants, quarterly quantitative updates, reuse in public materials, English translation for international brands, and channel-specific variants. Its fictional TechFlow example includes counts, award, location and expansion claims.
- **Decision:** No direct addition. Treat the example and cadence as template guidance, and verify factual claims in a real application.
- **Comparison:** Stronger on standardizing company descriptions across PR, proposals and social channels. UXI `brand-to-interface.md` is more specific to product UI: translate voice into actual labels, errors, recovery and support messages, while prioritizing clarity and user control. The guide's boilerplate structure does not by itself ensure concise or task-relevant interface content; quarterly updates are not a UXI-wide rule.
- **Genuine UXI-scope addition:** None. Existing voice-to-interface mapping and content clarity requirements cover the applicable part.

### `lib/components/brand-essence-component.md`

- **Evidence:** Frames essence as 1–3 words, a final filter for all brand decisions, internal rather than literal public copy, organization-wide understanding, and a single essence that “never changes, only evolves.” Provides functional/emotional/aspirational variants, a word-clustering exercise and a product example mapping essence to interface, communication and support.
- **Decision:** No addition as a framework. The interface manifestation example can serve as a prompt, but not as a validated design rule or evidence that the interface achieves the stated feeling.
- **Comparison:** More explicit on internal brand synthesis and examples across touchpoints. UXI `brand-to-interface.md` already maps approved brand decisions to semantic roles, tokens/assets and consuming components/states, and explicitly warns that aspiration does not substantiate capability or user benefit. UXI calls for actual state/contrast checks and validation; this component gives a subjective single-question alignment test and asserts permanence without an evidence/ownership process.
- **Genuine UXI-scope addition:** None. The existing traceable decision-to-interface handoff is more operational and appropriately qualified.

### `lib/components/brand-mantra-component.md`

- **Evidence:** Presents a three-part emotional/descriptive/function formula, attributes the concept to Kevin Lane Keller, labels the mantra internal (not tagline), and offers a Nike example, fictitious edtech phrase, Disney short example, expanded phrase option, and a three-question decision filter. It asserts every employee should know it.
- **Decision:** No UXI addition. The examples and formula are brand-strategy choices, not universal product design constraints.
- **Comparison:** More explicit about compressing brand positioning into a memorable internal phrase. UXI `brand-to-interface.md` handles the relevant bridge by translating approved voice and identity into real interface messages and component state choices. This mantra guide does not specify how to resolve conflicts with task clarity, accessibility or product constraints, or how the filter is validated.
- **Genuine UXI-scope addition:** None. UXI already directs teams to record unresolved conflicts between brand expression, usability, accessibility and technical constraints.

### `lib/components/brand-promise-component.md`

- **Evidence:** Structures a promise with evidence, experience and measurement; says to choose the largest consistently delivered benefit and not promise what cannot be fulfilled 100% of the time. Lists functional, emotional, social and aspirational variants and a hierarchy from parent promise to product and touchpoint promises. Example proposes “total” real-time financial clarity and cites a five-minute dashboard refresh, NPS and time to first action.
- **Decision:** No UXI addition as written. The principle of substantiating claims is relevant, but absolute 100% delivery and the example metrics should not be adopted as UXI rules or assumed measures of user experience.
- **Comparison:** More structured than the other components in connecting claim, evidence, experience and measurement. UXI `brand-to-interface.md` likewise says product claims must be substantiated separately and calls for mapping voice to actual states and validating representative applications. UXI is more careful about evidence scope and limits: a refresh interval does not necessarily prove “total clarity,” and NPS/time-to-action alone do not establish that a promise is understood or fulfilled.
- **Genuine UXI-scope addition:** None. Claim substantiation and claim-specific validation already exist in UXI; adding a universal promise worksheet or measurement list would broaden scope without adding stronger method.

## Cross-file conclusion

This set comprises brand inspiration guidance, squad template/workflow procedures, and internal brand strategy components. Its repeated interface references (essence expressed in product/interface, brand voice, and promise experience) are illustrative prompts, not usable interface contracts or validated UX evidence. The relevant UXI bridge is already more complete in `brand-to-interface.md`: approved decisions become token/asset and component/state mappings with evidence, ownership and status, while aspirations and product claims remain separately substantiated. `design-system.md` and `visual-systems-and-engineering.md` also provide stronger observed/proposed/validated distinctions, task/platform fit, accessibility and proportionate documentation. No UXI changes are justified by these eight files.
