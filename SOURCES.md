# Sources and attribution

Registry reviewed: 2026-11-22. Source IDs are stable identifiers used in `skills/ux-ui-intelligence/references/taxonomy.json`. A review date records URL/scope review, not the source's publication/update date. Evidence classes distinguish normative standards, practice guidance, primary research, books, examples, and format documentation. This bundle is a practice synthesis, not a systematic literature review.

No upstream skill or source file is copied wholesale. Consult each source for full context. Authors and licensors retain rights to their material.

## Human-computer interaction and accessibility

- `SRC-001` | W3C | Standard | [Web Content Accessibility Guidelines (WCAG) 2.2](https://www.w3.org/TR/WCAG22/) | Normative web accessibility criteria; conformance requires checking the applicable criteria and scope. Reviewed 2026-11-22.
- `SRC-002` | W3C | Practice guidance | [ARIA Authoring Practices Guide](https://www.w3.org/WAI/ARIA/apg/) | Interaction patterns and examples for accessible rich widgets; examples are not the only valid implementation and do not replace testing. Reviewed 2026-11-22.
- `SRC-003` | ISO | Standard | [ISO 9241-210:2019, Human-centred design for interactive systems](https://www.iso.org/standard/77520.html) | Human-centered design process guidance; standard text may require purchase and is not reproduced here. Reviewed 2026-11-22.
- `SRC-004` | Nielsen Norman Group | Practice guidance | [10 Usability Heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/) | Expert inspection prompts; a heuristic match is not proof of user harm. Reviewed 2026-11-22.
- `SRC-005` | Nielsen Norman Group | Practice guidance | [Journey Mapping 101](https://www.nngroup.com/articles/journey-mapping-101/) | Journey mapping terminology and process; choose artifact depth for the decision. Reviewed 2026-11-22.
- `SRC-006` | Don Norman | Book | [The Design of Everyday Things](https://jnd.org/books/) | Design and affordance concepts; consult full context and avoid reducing complex ideas to slogans. Reviewed 2026-11-22.
- `SRC-007` | Shneiderman et al. | Book | *Designing the User Interface: Strategies for Effective Human-Computer Interaction*, 7th ed. (Pearson; ISBN 978-0-13-750310-4). | Broad interaction design reference, not primary evidence for every recommendation. Bibliographic record retained from baseline; edition details not independently verified in this pass.
- `SRC-015` | W3C WAI-ARIA APG | Practice guidance | [Combobox Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/) | Editable/select-only input with listbox, grid, tree, or dialog popup; alternatives have different keyboard/value semantics. Reviewed 2026-11-22.
- `SRC-016` | W3C WAI-ARIA APG | Practice guidance | [Grid Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/grid/) | Composite keyboard navigation and editing; role=grid adds obligations and should not be applied to a static semantic table. Reviewed 2026-11-22.
- `SRC-017` | W3C WAI-ARIA APG | Practice guidance | [Patterns index](https://www.w3.org/WAI/ARIA/apg/patterns/) | Canonical reference for menu button, dialog, tabs, tooltip, listbox, tree, and related patterns; examples are implementation guidance, not blanket requirements. Reviewed 2026-11-22.
- `SRC-026` | Cockburn, Gutwin, Greenberg | Primary research/model | [A Predictive Model of Menu Performance](https://doi.org/10.1145/1240624.1240723) | CHI 2007 model and empirical comparison of four menu designs combining pointing, visual search, and decision time. Older, task-specific experiment; use for tradeoff framing, not universal prescriptions. Retrieved 2026-11-22.
- `SRC-027` | Starke et al. | Primary research | [Examining the User Evaluation of Multi-List Recommender Interfaces](https://doi.org/10.1145/3581930) | Two studies of food recommendation lists found mixed satisfaction and choice-difficulty results; domain and interface specific. Published 2023, retrieved 2026-11-22.

## UX, information architecture, and interaction

- `SRC-010` | Community example | Example | [Kushal Commits, UX Skills](https://github.com/kushal-commits/ux-skills) | Used only as a topic map; this repository does not incorporate its skill text. Current license not independently rechecked in this pass.
- `SRC-018` | GOV.UK Design System | Practice guidance | [Components catalog](https://design-system.service.gov.uk/components/) | Public-service component patterns across inputs, feedback, navigation, and pagination; context-specific, not universal rules. Retrieved via public GitHub API and site 2026-11-22.
- `SRC-019` | GOV.UK Design System | Practice guidance | [Notification banner](https://design-system.service.gov.uk/components/notification-banner/) | Distinguishes service/context messages from validation and linear-journey confirmation; documentation identifies open research questions about attention and dismissal. Retrieved via `gh api` 2026-11-22.
- `SRC-020` | GOV.UK Design System | Practice guidance | [Error summary](https://design-system.service.gov.uk/components/error-summary/) | Focused summary linked to invalid answers, alongside field-level errors; pattern for GOV.UK form pages. Retrieved via GitHub 2026-11-22.
- `SRC-021` | GOV.UK Design System | Practice guidance | [Pagination](https://design-system.service.gov.uk/components/pagination/) | Numbered content/result navigation; says not to paginate a single page and cautions about automatic infinite scroll and keyboard access. Context-specific service guidance. Retrieved via GitHub 2026-11-22.
- `SRC-024` | GOV.UK Design System | Source repository | [Component source](https://github.com/alphagov/govuk-design-system/tree/main/src/components) | Canonical component documentation source. Repository metadata declares MIT. Inspected with `gh api`, no clone, 2026-11-22.

## Visual design, data, and motion

- `SRC-008` | Emil Kowalski | Example | [Skills for designers and engineers](https://github.com/emilkowalski/skills) | Practical motion craft reference; current license not independently rechecked in this pass.
- `SRC-009` | LottieFiles | Example/practice guidance | [Motion Design Skill](https://github.com/LottieFiles/motion-design-skill) | Implementation-agnostic motion reference; current license not independently rechecked in this pass.
- `SRC-011` | Apple | Practice guidance | [Human Interface Guidelines: Motion](https://developer.apple.com/design/human-interface-guidelines/motion.md) | Platform-specific motion guidance; reviewed 2026-11-22.
- `SRC-012` | Google | Legacy practice guidance | [Material Design 2: Data tables](https://m2.material.io/components/data-tables) | Legacy Material 2 reference, not current Material 3 guidance. Reviewed 2026-11-22.
- `SRC-022` | IBM Carbon Design System | Practice guidance | [Data table accessibility](https://www.carbondesignsystem.com/building-blocks/core/components/data-table/accessibility) | Keyboard and state conventions for Carbon table variants; pagination is separate and implementation-specific. Reviewed 2026-11-22.
- `SRC-023` | IBM Carbon Design System | Source repository | [DataTable implementation/docs](https://github.com/carbon-design-system/carbon/tree/main/packages/react/src/components/DataTable) | Examples for sort, selection, expansion, filtering, and batch actions. Repository declares Apache-2.0. Inspected with `gh api`, no clone, 2026-11-22.
- `SRC-025` | Adobe Spectrum Web Components | Source repository | [Spectrum Web Components](https://github.com/adobe/spectrum-web-components) | Cross-platform implementation reference; repository declares Apache-2.0, not independent usability evidence. Metadata inspected with `gh api`, no clone, 2026-11-22.

## Skill format and evaluation

- `SRC-013` | Agent Skills | Format documentation | [Specification](https://agentskills.io/specification) | Skill directory/frontmatter/reference and progressive-disclosure format. Not UX content guidance. Retrieved 2026-11-22.
- `SRC-014` | OpenAI | Format documentation | [Build skills](https://developers.openai.com/plugins/build/skills) | OpenAI skill authoring guidance: focused workflows, concise instructions, references, and representative evals. Scope is OpenAI plugin skills. Retrieved 2026-11-22.

## License notes

The current repositories for Carbon and GOV.UK expose Apache-2.0 and MIT metadata respectively; metadata is not legal advice. USWDS returned `NOASSERTION` and was not used to assert a license. Community skills' current licenses were not rechecked; no files/text are copied. This project's MIT license applies only to original material here. Standards, books, vendor guidance, and repositories retain their own terms.
