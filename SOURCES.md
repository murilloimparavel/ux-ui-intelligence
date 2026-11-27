# Sources and attribution

Registry reviewed: 2026-11-22. Source IDs are stable identifiers used in `skills/ux-ui-intelligence/references/taxonomy.json`. A review date records URL/scope review, not the source's publication/update date. Evidence classes distinguish normative standards, practice guidance, primary research, books, examples, and format documentation. This bundle is a practice synthesis, not a systematic literature review.

No upstream skill is copied wholesale. The user-requested Design Markman squad is retained as a separate, commit-pinned reference archive with attribution and a dependency audit below. Consult each source for full context. Authors and licensors retain rights to their material.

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
- `SRC-028` | W3C WAI Cognitive and Learning Disabilities Accessibility Task Force | Supplemental guidance | [Making Content Usable for People with Cognitive and Learning Disabilities](https://www.w3.org/TR/coga-usable/) | W3C Working Group Note with user needs, patterns, examples, and test questions. Supplemental guidance beyond WCAG, not a normative conformance standard; apply with user input and context. Retrieved 2026-11-22.
- `SRC-029` | W3C WAI | Standard interpretation guidance | [Understanding WCAG 2.2](https://www.w3.org/WAI/WCAG22/Understanding/) | Explanatory material for success criteria; the WCAG 2.2 Recommendation in `SRC-001` remains normative. Use the level and scope of each criterion accurately. Reviewed 2026-11-22.
- `SRC-030` | W3C WAI-ARIA APG | Practice guidance | [Developing a Keyboard Interface](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/) | Focus and keyboard interaction guidance for ARIA widgets; not a substitute for selecting native semantics or testing assistive technology. Retrieved 2026-11-22.

## UX, information architecture, and interaction

- `SRC-010` | Community example | Example | [Kushal Commits, UX Skills](https://github.com/kushal-commits/ux-skills) | Used only as a topic map; this repository does not incorporate its skill text. Current license not independently rechecked in this pass.
- `SRC-018` | GOV.UK Design System | Practice guidance | [Components catalog](https://design-system.service.gov.uk/components/) | Public-service component patterns across inputs, feedback, navigation, and pagination; context-specific, not universal rules. Retrieved via public GitHub API and site 2026-11-22.
- `SRC-019` | GOV.UK Design System | Practice guidance | [Notification banner](https://design-system.service.gov.uk/components/notification-banner/) | Distinguishes service/context messages from validation and linear-journey confirmation; documentation identifies open research questions about attention and dismissal. Retrieved via `gh api` 2026-11-22.
- `SRC-020` | GOV.UK Design System | Practice guidance | [Error summary](https://design-system.service.gov.uk/components/error-summary/) | Focused summary linked to invalid answers, alongside field-level errors; pattern for GOV.UK form pages. Retrieved via GitHub 2026-11-22.
- `SRC-021` | GOV.UK Design System | Practice guidance | [Pagination](https://design-system.service.gov.uk/components/pagination/) | Numbered content/result navigation; says not to paginate a single page and cautions about automatic infinite scroll and keyboard access. Context-specific service guidance. Retrieved via GitHub 2026-11-22.
- `SRC-024` | GOV.UK Design System | Source repository | [Component source](https://github.com/alphagov/govuk-design-system/tree/main/src/components) | Canonical component documentation source. Repository metadata declares MIT. Inspected with `gh api`, no clone, 2026-11-22.

## Visual design, data, and motion

- `SRC-008` | Emil Kowalski | Example | [Skills for designers and engineers](https://github.com/emilkowalski/skills) | Practical motion craft reference; GitHub metadata reported MIT on 2026-11-22. Check individual asset provenance before reuse.
- `SRC-009` | LottieFiles | Example/practice guidance | [Motion Design Skill](https://github.com/LottieFiles/motion-design-skill) | Implementation-agnostic motion reference; GitHub metadata reported MIT on 2026-11-22. Check individual asset provenance before reuse.
- `SRC-011` | Apple | Practice guidance | [Human Interface Guidelines: Motion](https://developer.apple.com/design/human-interface-guidelines/motion.md) | Platform-specific motion guidance; reviewed 2026-11-22.
- `SRC-012` | Google | Legacy practice guidance | [Material Design 2: Data tables](https://m2.material.io/components/data-tables) | Legacy Material 2 reference, not current Material 3 guidance. Reviewed 2026-11-22.
- `SRC-022` | IBM Carbon Design System | Practice guidance | [Data table accessibility](https://www.carbondesignsystem.com/building-blocks/core/components/data-table/accessibility) | Keyboard and state conventions for Carbon table variants; pagination is separate and implementation-specific. Reviewed 2026-11-22.
- `SRC-023` | IBM Carbon Design System | Source repository | [DataTable implementation/docs](https://github.com/carbon-design-system/carbon/tree/main/packages/react/src/components/DataTable) | Examples for sort, selection, expansion, filtering, and batch actions. Repository declares Apache-2.0. Inspected with `gh api`, no clone, 2026-11-22.
- `SRC-025` | Adobe Spectrum Web Components | Source repository | [Spectrum Web Components](https://github.com/adobe/spectrum-web-components) | Cross-platform implementation reference; repository declares Apache-2.0, not independent usability evidence. Metadata inspected with `gh api`, no clone, 2026-11-22.
- `SRC-031` | MDN Web Docs | Implementation documentation | [`prefers-reduced-motion`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/%40media/prefers-reduced-motion) | CSS media feature for detecting an OS/user-agent motion preference; browser compatibility and implementation details can change. Not a normative WCAG criterion. Retrieved 2026-11-22.
- `SRC-032` | Chrome for Developers | Implementation guidance | [Same-document view transitions](https://developer.chrome.com/docs/modern-web-guidance/guides/ui-behaviors/same-document-transitions) | View Transition API implementation examples; explicitly calls out reduced motion, progressive fallback, and the need to manage programmatic focus. Not evidence that transitions improve usability for every task. Retrieved 2026-11-22.
- `SRC-033` | MDN Web Docs | Implementation documentation | [Animation performance and frame rate](https://developer.mozilla.org/en-US/docs/Web/Performance/Guides/Animation_performance_and_frame_rate) | Explains style/layout/paint/compositing costs and browser profiling; property cost is implementation- and device-dependent, so profile before prescribing. Retrieved 2026-11-22.
- `SRC-034` | Google Chrome Developers | Implementation example | [FLIP: First, Last, Invert, Play](https://developers.google.com/web/shows/supercharged/season-2/flip-microtip-2-supercharged) | Demonstrates FLIP as a layout-animation implementation technique. Does not establish that animation is useful, accessible, or needed for a particular product task. Retrieved via web search 2026-11-22.
- `SRC-038` | Android Developers | Platform-specific practice guidance | [Material Motion for Android](https://developer.android.com/codelabs/material-motion-android) | Introduces Container Transform, Shared Axis, Fade Through, and Fade patterns in the legacy MDC-Android context. Useful as a vocabulary/example set, not a universal interaction standard. Retrieved 2026-11-22.
- `SRC-039` | Android Developers | Platform implementation documentation | [Shared element transitions in Compose](https://developer.android.com/develop/ui/compose/animation/shared-elements) | Android Compose shared-element implementation and constraints; does not establish that spatial continuity is useful for every navigation task. Retrieved 2026-11-22.

## Design systems and interface engineering

- `SRC-035` | W3C Design Tokens Community Group | Community Group Final Report | [Design Tokens Format Module 2025.10](https://www.w3.org/community/reports/design-tokens/CG-FINAL-format-20251028/) | Defines an interoperable token exchange format and reference/group semantics. A W3C Community Group report, not a W3C Recommendation or a mandate to adopt tokens. Retrieved 2026-11-22.
- `SRC-036` | IBM Carbon Design System | Design-system implementation guidance | [Versioning guide](https://github.com/carbon-design-system/carbon/blob/021b5384a4ac7a77258b158228f547be8fb0a06e/docs/guides/versioning.md) | Carbon-specific package API and SemVer examples, inspected through `gh api` at the pinned commit without cloning. Illustrates one governance approach, not a universal component-system policy. Retrieved 2026-11-22.

## UX research and evaluation

- `SRC-037` | Larsen, Stallrich, Sengupta, Deng, Kohavi, Stevens | Peer-reviewed research review | [Statistical Challenges in Online Controlled Experiments: A Review of A/B Testing Methodology](https://doi.org/10.1080/00031305.2023.2257237) | 2024 review of online controlled experiments, including power, instrumentation/data quality, sample-ratio mismatch, and multiplicity. Large-scale online experimentation, not a direct prescription for small qualitative usability studies. Retrieved 2026-11-22.

## Skill format and evaluation

- `SRC-013` | Agent Skills | Format documentation | [Specification](https://agentskills.io/specification) | Skill directory/frontmatter/reference and progressive-disclosure format. Not UX content guidance. Retrieved 2026-11-22.
- `SRC-014` | OpenAI | Format documentation | [Build skills](https://developers.openai.com/plugins/build/skills) | OpenAI skill authoring guidance: focused workflows, concise instructions, references, and representative evals. Scope is OpenAI plugin skills. Retrieved 2026-11-22.

## License notes

The current repositories for Carbon and GOV.UK expose Apache-2.0 and MIT metadata respectively; metadata is not legal advice. USWDS returned `NOASSERTION` and was not used to assert a license. License checks for selected community skills are recorded with pinned revisions in the research notes; no upstream files/text are copied. This project's MIT license applies only to original material here. Standards, books, vendor guidance, and repositories retain their own terms.

## Motion skill research, 2026-11-22

The following MIT-licensed repositories were inspected remotely with `gh api`; their files were treated as examples and hypotheses, not scientific evidence or instructions for this project. Commit hashes pin the inspected revision. No skill text was copied or installed.

- [Emil Kowalski: animate and choreograph](https://github.com/emilkowalski/skills/tree/64eb3deb9a5fbfa041faf783e0bc3fd635872e9c/skills): useful distinctions between single transitions, group choreography, interruption, and motion restraint. Fixed frequency cutoffs and unconditional keyboard rules are editorial opinions.
- [LottieFiles motion design](https://github.com/LottieFiles/motion-design-skill/tree/d77a9fc8cb371cab1ba5420df5bfd232cd14c9bb): motion vocabulary and choreography. Brand personality and formulaic timing are context-dependent design suggestions.
- [Motion Ref](https://github.com/joepUI/motion-ref-skill/tree/55cb00f9b80da3ed904d21c6f4a61a25d54da597): progressive routing by UI scenario. Its duration ranges are not universal usability evidence.
- [Design Motion Principles](https://github.com/kylezantos/design-motion-principles/tree/4a9ca879f24a361f4dca4174fe2da0f67b5ddee3): separates creation from review and considers product context; designer weightings are the authors' interpretation.
- [Web Animation Skills](https://github.com/iart-ai/web-animation-skills/tree/ed3a045192679b24d32090ee7a983871311ababd): accessibility and web animation categories. Its advice to always preserve certain fades and apply global overrides needs case-by-case validation.
- [Motion.dev animations skill](https://github.com/199-biotechnologies/motion-dev-animations-skill/tree/3feedfb4dba8adae40fc9a5f9a23e3dda2121205): library-specific implementation examples; frame-rate and acceleration claims require measurement, and package APIs may change.

Technical cross-checks: [MDN Animation.cancel](https://developer.mozilla.org/en-US/docs/Web/API/Animation/cancel) documents cancellation and promise rejection; [web.dev animation performance](https://web.dev/articles/animations-guide) describes browser profiling and cautions against premature layer promotion. These implementation sources do not demonstrate improved usability for a particular interface.

### Additional motion research

Inspected 2026-11-22 using `gh api`, without cloning or installing:

- [Oil Motion](https://github.com/oil-oil/oil-motion/tree/07e31f2265f80caa8f2c1df825d85ac24a46307c), MIT: distinguishes continuous input, step-driven segments, and autonomous media playback. Its media-generation pipeline and external services are outside this skill's normal UI scope.
- [Web Motion Auditor](https://github.com/frankxai/awesome-motion-design-agent-skills/tree/e7dc6e2e728c918ffcea5edb2d7c94e2a6f7785d/skills/web-motion-auditor), CC0: audit probes for focus, input, interruption, failure, and evidence limitations. Its proposed fixes are context-dependent rather than automatic.
- [Claude Design Skills](https://github.com/freshtechbro/claudedesignskills/tree/1da73febff0c3e1dfefc07f8a5ef8f7d1dfdb6cd), MIT: surveyed its library-oriented skill inventory; package choice and version-specific examples require current official documentation and project fit.
- Revisited the pinned Emil skills for gesture and review contracts and the pinned iart Lottie skill. Claims such as universal frame rates, mandatory springs, fixed file-size savings, or a universally preferred runtime were not adopted.

Cross-checks: [WCAG 2.2 SC 2.2.2](https://www.w3.org/TR/WCAG22/#pause-stop-hide) is normative; [W3C Understanding](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html) is explanatory. [MDN transition-behavior](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/transition-behavior) describes discrete transitions and compatibility; [Chrome View Transitions](https://developer.chrome.com/docs/modern-web-guidance/guides/ui-behaviors/same-document-transitions) describes snapshot and focus handling. These sources do not prove user outcomes.

## Vendored design-system squad

- [Design Markman squad](https://github.com/murilloimparavel/aiox-scraping/tree/1b7a97ec51abc0d1354557523da9cc2c849be4f6/squads-filtered/design-markman), imported at commit `1b7a97ec51abc0d1354557523da9cc2c849be4f6` at the user's request. The selected subtree contains 198 source files of tasks, workflows, checklists, protocols, templates, data, and scripts. Its `squad.yaml` metadata declares MIT; the upstream repository API did not report a root license file. The imported source is retained for reference with provenance and dependency gaps documented in the bundle. See `skills/ux-ui-intelligence/references/design-markman/IMPORT.md` and `dependencies/README.md`. The repository-specific orchestration guidance is an original adaptation, not a replacement for the upstream source or project-specific requirements.

### Eight-domain follow-up, 2026-11-22

Public trees were inspected through `gh api` without cloning: [GOV.UK Design System](https://github.com/alphagov/govuk-design-system), [WAI-ARIA APG](https://github.com/w3c/aria-practices), [Carbon](https://github.com/carbon-design-system/carbon), [USWDS](https://github.com/uswds/uswds), and [Fluent UI](https://github.com/microsoft/fluentui). Metadata and tree paths were inspected; specific guidance used was cross-checked with the links below. Repository examples are design-system guidance, not universal empirical proof.

- [W3C cognitive focus objective](https://www.w3.org/WAI/WCAG2/supplemental/objectives/o5-user-focus/): supplemental guidance on interruptions and orientation, not a conformance criterion.
- [GOV.UK date input](https://design-system.service.gov.uk/components/date-input/) and [validation](https://design-system.service.gov.uk/patterns/validation/): task-specific public-service patterns; locale, policy, and platform may differ.
- [NIST research methods](https://www.nist.gov/itl/iad/human-centered-technologies/methodology): method definitions and scope; not a universal sample-size or causal-inference rule.


## AIOX squad comparison, 2026-11-27

Inspected the selected `squads-filtered` directories at [commit 1b7a97ec51abc0d1354557523da9cc2c849be4f6](https://github.com/murilloimparavel/aiox-scraping/tree/1b7a97ec51abc0d1354557523da9cc2c849be4f6/squads-filtered) using a filtered local checkout. The source is a collection of prompts and process templates, not independent evidence of user outcomes or compliance. Brand identity guidance adapts ideas from brand-squad-sav (guidelines and touchpoint migration), brand-synkra (brand book and coherence), brand-factory (structured brand configuration), spfp-branding (voice by context), and design-elite (logo applications). Design-system theming guidance draws on design-markman and design-squad-sav. UX Audit and Design Spec were reviewed as product-specific examples; the skill already covers scoped review, evidence and acceptance criteria. Fixed scores, participant counts, project-specific dependencies and unsupported universal claims were not adopted. No additional upstream squad files were copied.
