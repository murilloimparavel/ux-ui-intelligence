# Wave 40 brand pattern review

Scope: eight pinned snapshot files under `brand-squad-sav/lib/patterns/`, compared with UXI's `SKILL.md`, `references/foundations/human-behavior-and-cognition.md`, `visual-ui.md`, `visual-systems-and-engineering.md`, `interaction-and-states.md`, `workflows/design-system.md`, and `workflows/brand-to-interface.md`. Review is limited to knowledge transferable into digital product UX/UI. No claims of external validation or implementation are made.

## Summary

No standalone brand strategy pattern warrants transfer as-is. Most useful interface-facing ideas are already covered in greater detail by UXI's hierarchy, cognition, visual system, interaction, and brand translation guidance. Several snapshot prescriptions make unsupported universal claims or rely on brand marketing examples. Keep brand-only strategy (authority building, positioning, category reach, brand rituals) out of UXI. The only possible small improvement is an explicit reminder within brand-to-interface or visual UI that brand salience/consistency must be checked in actual task contexts and states, but existing guidance substantially covers this already, so no change is recommended from this tranche.

## Per-file findings

### `authority-pattern.md`

- **Evidence:** Defines authority as demonstrated expertise and lists social proof, content, recognition, media, and history; recommends cases, logos, publications, awards, PR, and a staged month 1-12 program. Cautions against arrogance, unsupported proof, and inconsistency.
- **Decision:** Do not transfer the authority-building strategy or its schedule. UXI can use verified evidence and truthful claims when designing interfaces, but marketing authority mechanisms are outside its remit.
- **Clarity/detail comparison:** Clear, actionable for brand marketing, but not a UI pattern. UXI is more precise for product claims: `brand-to-interface.md` says aspirational identity is not proof of capability and product claims need substantiation; `interaction-and-states.md` disallows invented promises or causes.
- **Already better covered:** Yes for UXI-relevant trustworthiness and evidence boundaries. Snapshot adds no distinct product-interface guidance.

### `consistency-pattern.md`

- **Evidence:** Five dimensions (visual, verbal, experiential, temporal, cross-channel), then guidelines, templates, review, training, audits; permits flexibility within guidelines and lists inconsistency symptoms. Its “change execution, never principles” rule is absolute.
- **Decision:** Do not import the five-dimension marketing checklist wholesale. Retain the product-relevant principle that shared patterns should be consistent while task/platform differences remain intentional.
- **Clarity/detail comparison:** Snapshot is accessible but does not define states, owners, evidence, or how to distinguish inconsistency from legitimate variation. UXI `visual-systems-and-engineering.md` explicitly distinguishes shared decisions from valid variation and calls out component states; `brand-to-interface.md` maps brand decisions to semantic roles, components, states, sources, and owners.
- **Already better covered:** Yes, in more operational and appropriately scoped form. Avoid adopting “never change principles” as a UXI rule.

### `contrast-pattern.md`

- **Evidence:** Advises mapping category codes, breaking 1-2 codes, retaining parity, and testing attention without confusion. Warns that irrelevant or excessive contrast can alienate.
- **Decision:** Do not transfer category-differentiation strategy. Interface-relevant contrast means visual hierarchy, readable foreground/background combinations, and clear focus, not simply standing apart from category conventions.
- **Clarity/detail comparison:** The category process is concrete, but “the brain notices differences, not similarities” is overgeneralized and the examples are brand campaigns. UXI `visual-ui.md` starts from surface purpose and content hierarchy; `brand-to-interface.md` requires checking actual color pairs and focus indicators against accessibility requirements.
- **Already better covered:** Yes for interface contrast and hierarchy. No need for an additional rule to contrast with competitors.

### `focus-pattern.md`

- **Evidence:** Focus is defined as narrowing audience, benefit, category, message, and channel; recommends Pareto-style prioritization and cutting/subordinating the rest. Tests include one-sentence description and saying no to misaligned opportunities.
- **Decision:** Do not transfer brand portfolio or market focus. For interface design, the transferable notion is to prioritize the user's task and content hierarchy, already present in UXI.
- **Clarity/detail comparison:** Concrete strategic prompts, but “20% produces 80%” is presented as a process without evidence and the advice to cut does not fit task coverage. UXI `visual-ui.md` differentiates marketing, operations, and reading surfaces; `SKILL.md` directs work from user goal, task constraints, and actual system.
- **Already better covered:** Yes for UXI scope; the business strategy dimensions are not UXI knowledge.

### `repetition-pattern.md`

- **Evidence:** Recommends repeated distinctive assets, central messages, narrative structures, rituals, and vocabulary; says to repeat concepts but vary executions. Gives a “Rule of 7,” memory decay in weeks, and always-on presence as frequency guidance.
- **Decision:** Do not transfer the frequency claims or campaign advice. Keep repeated interface patterns consistent only where that helps users recognize controls, states, and outcomes.
- **Clarity/detail comparison:** Easy to apply for brand campaigns, but “7+ exposures” and decay claims are unsupported in this snapshot and not conditioned on task or context. UXI cognition frames recognition, memory, attention, and salience as questions, cautions against importing laws as proof, and notes repeated banners/badges can lose salience. `visual-systems-and-engineering.md` treats repeated UI patterns as system decisions.
- **Already better covered:** Yes. UXI is more nuanced about recognition and competing signals and avoids a universal repetition dose.

### `ritual-pattern.md`

- **Evidence:** Defines a ritual as a repeated symbolic behavior and supplies trigger, sequence, object, meaning, community; lists consumption, purchase, temporal, social, and digital examples plus creation steps and frequency/social metrics. It says never force rituals.
- **Decision:** Do not transfer brand ritual creation or loyalty metrics. UXI may support a naturally recurring user task with predictable interaction, but should not add steps or symbolism absent a user goal.
- **Clarity/detail comparison:** The element list is clear but growth/community examples do not establish usefulness for product tasks. UXI `SKILL.md` says add onboarding, notifications, or interaction only when they resolve an evidenced need; optimize effort, confidence, and recovery. `interaction-and-states.md` covers repeat activation and cancellation where relevant.
- **Already better covered:** Yes for relevant repeated product interaction. Brand/community ritual strategy is out of scope.

### `salience-pattern.md`

- **Evidence:** Frames salience as mental availability at purchase, proposing distinctive assets, broad reach, continuous communication, multiple Category Entry Points, and measures such as top-of-mind and share of voice. Examples are Coca-Cola, Mastercard, and Magazine Luiza.
- **Decision:** Do not transfer category penetration or marketing KPIs. The interface-relevant concern is whether task-critical information and actions are findable and perceptually prominent in context.
- **Clarity/detail comparison:** The snapshot is specific to category purchase memory and uses “first brand recalled” as a simplification. UXI cognition separates recognition/memory from findability and understanding and asks whether emphasis helps distinguish the next action or creates competing alerts. `visual-ui.md` specifies hierarchy from surface purpose.
- **Already better covered:** Yes for product salience and memory, with clearer diagnostic distinctions and contextual limits.

### `simplicity-pattern.md`

- **Evidence:** Says remove elements that do not contribute, one message per piece, simple vocabulary, clear hierarchy, elevator test, cut 50%; prescribes tagline length, homepage hero structure, one email objective, one idea per post, one concept per slide, and one CTA.
- **Decision:** Do not transfer numeric or channel-specific prescriptions. Transfer only the general goal of reducing irrelevant complexity when it improves comprehension or task completion, already stated in UXI.
- **Clarity/detail comparison:** Practical and concise for marketing assets, but “remove anything” and fixed content recipes can hide options or omit necessary context. UXI `human-behavior-and-cognition.md` says reduce irrelevant steps while recognizing that collapsing choices can hide useful options or lengthen paths; `visual-ui.md` sets hierarchy from actual surface purpose; `brand-to-interface.md` prioritizes clarity in product messages.
- **Already better covered:** Yes, and more safely: UXI provides context-sensitive criteria rather than word counts or universal layout recipes.

## Transfer recommendation

No new UXI content recommended. The closest useful crosswalk is already explicit: brand identity is mapped to product tokens, components, and states; visual hierarchy is task- and surface-specific; cognitive principles form questions rather than universal laws; and consistency allows intentional variation. If a future concrete interface review identifies a gap, address that scoped task with rendered examples and relevant states rather than importing these brand patterns wholesale.
