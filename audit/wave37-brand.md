# Wave 37 brand squad review

## Scope and method

Reviewed exactly the eight requested files from the pinned snapshot `work/aiox-source/squads-filtered/brand-squad-sav/docs/`: `cross-squad-integration-guide.md`, `faq.md`, `framework-selection-guide.md`, `getting-started.md`, `naming-and-domain-policy.md`, `naming-conventions.md`, `squad-overview.md`, and `style-guide.md`. Compared them with the UXI skill and especially `references/workflows/design-system.md` and `references/workflows/brand-to-interface.md`. Content review only. No roles, policies, defaults, agents, or procedures from the source are adopted or executed.

## Per-file findings

### `cross-squad-integration-guide.md`

- **Evidence:** Maps Brand to Marketing, Product, Sales, People/Culture, and Design using deliveries, inputs, contact points, and rules. Its collaboration protocol says squads consult Brand before making brand materials, brand updates go to all squads, feedback is quarterly, conflicts escalate to Brand Strategist, and alignment meets monthly.
- **Decision:** No direct UXI addition. This is organizational operating guidance with named squads, escalation roles, and meeting cadence that do not generalize to product interface work.
- **Comparison:** More explicit about cross-functional branding exchanges and touchpoints. UXI is stronger for an interface design handoff: `brand-to-interface` maps approved decision/asset to semantic role, token or asset, consuming component/state, source/owner, status, and evidence. It also says to scale approval and notification to scope, rather than assume this guide's fixed cadence or authority structure.
- **Genuine UXI-scope addition:** None. Existing handoff mapping and consumer notification guidance cover the interface-relevant portion.

### `faq.md`

- **Evidence:** Directs users to getting-started, project types, framework selection, style/naming conventions, governance policy, audit/crisis processes, and cross-squad guidance. It recommends combining two or three frameworks and references a crisis response timeline.
- **Decision:** No UXI addition. This FAQ routes users through the Brand Squad's own resource set and assumes those documents and roles.
- **Comparison:** Clear as a quick navigation index for that squad. UXI is more precise for interface work because it routes by user goal and task to relevant workflow/reference material, and preserves narrow scope instead of imposing a broad brand process. Brand framework count and crisis response prescriptions are outside UXI's competence.
- **Genuine UXI-scope addition:** None.

### `framework-selection-guide.md`

- **Evidence:** Recommends brand frameworks by objective, company stage, project phase, and common combinations. The rule of thumb says to use two or three complementary frameworks, never one alone.
- **Decision:** Do not import framework mappings or the fixed combination rule into UXI. At most, the guide illustrates a useful structure for choosing methods by objective and context, but UXI already selects methods based on the user goal, evidence, constraints, and uncertainty.
- **Comparison:** Source has more brand-specific framework names and a compact lookup matrix. UXI is stronger for interface decisions because it emphasizes evidence, scope and alternatives, and avoids prescribing methods as universal defaults. These branding recommendations are not validated UXI practice.
- **Genuine UXI-scope addition:** None.

### `getting-started.md`

- **Evidence:** Introduces agents, frameworks, templates, checklists, phrases, and reusable library resources; routes new brand, rebrand, naming, and audit projects; suggests selecting frameworks, templates, checklists, inspiration, and following discovery-to-launch phases.
- **Decision:** No UXI addition. It is an onboarding map for a specific squad and its artifact taxonomy.
- **Comparison:** More useful for starting work inside that Brand Squad. UXI's skill and index give clearer task-based routing for UX/UI work and caution against requiring a catalog, full inventory, or extensive process when the request is focused. Brand-specific project phases are not a default for interface tasks.
- **Genuine UXI-scope addition:** None.

### `naming-and-domain-policy.md`

- **Evidence:** Sets naming criteria including Brazilian Portuguese pronunciation, semantic screening in Portuguese/English/Spanish, INPI and domain/handle availability; sets domain acquisition priority, a premium purchase threshold of R$5,000, account/renewal/DNS management, and named validation and registration roles.
- **Decision:** No addition to UXI. These are trademark, legal, procurement, and domain-operations policies. Do not represent UXI as verifying legal or domain availability.
- **Comparison:** Much more specific than UXI on brand naming and domain procurement. `brand-to-interface` explicitly cautions against promising trademark availability, which is the relevant UXI boundary. UXI is stronger for translating approved names and assets into interface conventions without taking over legal clearance.
- **Genuine UXI-scope addition:** None. Existing boundary is adequate.

### `naming-conventions.md`

- **Evidence:** Prescribes lowercase kebab-case file/directory names, `.md` documents, naming patterns by artifact type, directory layout, Portuguese document titles, heading conventions, and guidance on splitting versus editing files.
- **Decision:** Do not adopt the source's paths, naming templates, or Markdown-only rule. Follow each target project's actual repository conventions.
- **Comparison:** Source gives concrete conventions for its own squad. UXI's design-system workflow is more appropriate to product systems: document only the selected tranche and match existing documentation infrastructure and formats. Repository naming standards are not UXI design guidance.
- **Genuine UXI-scope addition:** None.

### `squad-overview.md`

- **Evidence:** Describes mission and directory taxonomy across agents, workflows, tasks, frameworks, references, archive, templates, checklists, phrases, library, projects, voice, swipe, scripts, and data. States principles of practical, consistent, evidence-based, modular, Portuguese-first work.
- **Decision:** No direct UXI addition. The directory structure and mission belong to the source squad.
- **Comparison:** Useful concise orientation to that squad's resources. UXI's design-system reference has stronger actionable boundaries: inventory only enough to decide, preserve observed/proposed/implemented/validated distinctions, select work by task value and risk, and govern actual consumers. Source's “evidence-based” principle is broad and does not itself define evidence or validation.
- **Genuine UXI-scope addition:** None. Its broad principles are already represented more concretely in the skill and workflows.

### `style-guide.md`

- **Evidence:** Requires pt-BR, correct accents, translations for technical terms where useful, a fixed document heading structure, short direct prose, active voice, specific wording, code formatting for paths, number/percentage conventions, update dates, and changelog entries.
- **Decision:** No UXI addition. Do not transfer its language, heading, or number-format rules to UXI deliverables; respond in the user's language and follow local artifact conventions.
- **Comparison:** More prescriptive for editing this Brand Squad's documentation. UXI is stronger about separating evidence, interpretation, and proposal, marking unknowns, and scaling deliverables to task scope. The source's ideal sentence length and paragraph limits are stylistic constraints, not interface quality requirements.
- **Genuine UXI-scope addition:** None.

## Cross-file conclusion

These documents mainly govern Brand Squad onboarding, its own files and artifacts, brand-framework selection, naming/domain operations, and inter-squad collaboration. They do not add product-interface design-system guidance. The most relevant UXI concern, cross-team handoff from approved brand decisions into interface implementation, is already covered in `brand-to-interface.md`, including evidence/status mapping, ownership, affected consumers, conflicts, and migration prioritization. No changes to UXI are justified by this set. The source is more operationally detailed within its own domain; UXI remains stronger and more applicable for evidence-based, bounded interface work.
