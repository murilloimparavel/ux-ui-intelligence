# Second audit report: UX/UI Intelligence for Codex

Date: 2026-11-22
Repository: `murilloimparavel/ux-ui-intelligence`
Baseline commit: `009eac8` (the first-audit changes were already present as uncommitted work and were preserved)
Scope: deeper knowledge coverage, component-level decision guidance, Codex-forward behavior, source review, and local QA. No clone, dependency install, push, publication, or global skill installation was performed.

## Executive result

**PASS with explicit limitations.** The structure from the first audit remains intact. The content now gives Codex stronger decision criteria for a broader set of real interface tasks, distinguishes similarly named patterns with different keyboard/focus semantics, documents when to leave the interface simpler, and records evidence strength and source scope.

This is a curated practical skill, not a complete HCI textbook, design-system implementation library, WCAG conformance certification, or user-validated product specification.

## Coverage and component inventory

The skill now routes across six knowledge domains represented by nine focused foundation references:

1. Human factors and cognition.
2. Journeys and information architecture.
3. Interaction and component patterns.
4. Visual UI and systems.
5. Motion design.
6. Evaluation, accessibility, and research operations.

The catalog has **61 stable concepts**: 9 foundations, 10 component families, 8 decision matrices, 4 workflows, and 30 component/pattern records. Each concept has a unique canonical ID/title, a direct canonical owner/reference, six-domain membership, unique aliases, resolvable relation IDs and source IDs, evidence level, definition, status, and review date.

| Component area | Coverage added or strengthened | Remaining limitation |
| --- | --- | --- |
| Inbox and messaging | Shared queues, case triage, threads, composers, assignments, notification inboxes, drafts, attachment/send/retry/offline/duplicate states. | Product-specific presence, delivery receipts, privacy expectations, and concurrency behavior need local evidence. |
| Search and filters | Inline, autocomplete, facets, filter builder, saved views, quick switcher, scope/normalization, local vs server, race handling, URL state, privacy, metrics. | Search ranking relevance and query language require product/data-specific validation. |
| Forms and inputs | Text/number/date, select, checkbox/radio/switch, file, textarea, combobox, field/page errors, server errors, validation timing and recovery. | No framework-specific implementation recipe; exact control choice depends on option volume, locale, validation, and platform support. |
| Navigation, menus, overlays | Breadcrumbs, tabs, disclosures, ordinary nav links, menu/context menu, skip links, command palette, dialog/drawer/page, focus and return. | Nested overlay stacks and real assistive-technology/browser combinations were not run. |
| Cards, lists, tables, grids | Semantic table vs application grid, sort state, row actions, bulk selection scope, expansion, pagination, virtualization, responsive comparison. | Virtualized grids and spreadsheet-like editing require implementation-specific testing. |
| Dashboards and charts | Decision-first chart selection, bar/line/composition/table alternatives, units/time/denominator, zero vs missing, no-chart alternatives. | Statistical uncertainty and domain-specific visualization standards need deeper specialist review. |
| Settings and permissions | Goal grouping, role/capability/resource scope, affected users, preview/reversibility, UI/server authorization boundary. | The skill cannot infer a product's real authorization model. |
| Onboarding, feedback, notifications | Inline status, error summary, toast, banner, confirmation, progress, empty state, checklist, just-in-time guide, tour and no-extra-layer option. | Notification effectiveness and long-term onboarding retention need local studies. |
| Collaboration | Ownership, stale/conflict, offline state, draft preservation, safe retry, no silent overwrite. | No collaboration protocol/CRDT/locking implementation guidance; those need domain-specific architecture. |

Per-pattern detailed guidance lives in the canonical family references and stable `UXI-PAT-*` entries in `taxonomy.json`. The catalog keeps task definition, when/when-not-to-use, preconditions, alternatives/tradeoffs, accessibility, performance, states, recovery, illustrative cases, and validation together where relevant. Illustrative examples are marked as such and are not presented as studied customer behavior.

## Decision quality and architecture

Kept one Codex skill with the established index and progressive references. A split into separate skills would duplicate activation and shared principles; a single large reference would load irrelevant patterns. The six domains are taxonomy groupings over smaller references so retrieval can remain narrow without losing domain ownership.

Expanded the decision matrices with contrastive cases that show both a useful pattern and when a simpler solution is better. Examples include: no filter panel for a small bounded list, no chart for a single value, no pagination for a collection that fits, no mandatory tour for an already clear task, no modal for a one-line inline filter, and no animation on high-frequency search updates. Explicitly states that click count alone is not a quality measure; task clarity, effort, accuracy, confidence, and recovery matter.

The `SKILL.md` now instructs Codex to inspect current UI/data/design-system conventions before recommending or implementing, state interaction contracts and meaningful states, preserve scope, and follow project validation instructions. No new UI metadata, dependencies, or host-specific APIs were added.

## Sources and research

`SOURCES.md` now contains 27 stable source IDs with type, scope/limitations, review/retrieval date, and relevant attribution. All 27 are used by taxonomy records; no undefined or unused source IDs were found by the audit check.

- **Standards and authoritative patterns:** WCAG 2.2 and WAI-ARIA APG. APG's combobox and grid patterns distinguish input/value selection from composite cell navigation; a `grid` role adds keyboard/focus obligations and is not a styling upgrade for a static table. [WAI-ARIA APG Grid Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/grid/), [WAI-ARIA APG Combobox Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/), [WCAG 2.2](https://www.w3.org/TR/WCAG22/).
- **Maintained design-system guidance:** Carbon data-table accessibility covers keyboard sort behavior, `aria-sort`, naming, and variant distinctions. GOV.UK component guidance distinguishes error summary, notification banner, and pagination; these are context-specific recommendations. GOV.UK explicitly cautions about automatic infinite scroll for keyboard users and notes open research questions about notification banners. [Carbon data table accessibility](https://www.carbondesignsystem.com/building-blocks/core/components/data-table/accessibility), [GOV.UK components](https://design-system.service.gov.uk/components/), [GOV.UK notification banner](https://design-system.service.gov.uk/components/notification-banner/).
- **Primary research:** Cockburn, Gutwin, and Greenberg's CHI 2007 menu model combines target pointing, novice visual search, and expert decision time; the study's scope does not justify universal menu rules. Starke et al. (2023) found mixed choice-difficulty/satisfaction results across food recommender list conditions, cautioning against “fewer choices always wins” or “grouping always helps.” [CHI 2007 menu model](https://doi.org/10.1145/1240624.1240723), [2023 multi-list recommender study](https://doi.org/10.1145/3581930).
- **GitHub CLI research:** `gh search repos` returned mostly community design-system results; these were not promoted to evidence. Read-only `gh api` calls examined repository metadata and content for `carbon-design-system/carbon` (Apache-2.0), `alphagov/govuk-design-system` (MIT), `uswds/uswds` (`NOASSERTION`, no license claim), and Adobe Spectrum Web Components (Apache-2.0). Retrieved Carbon DataTable source/docs and GOV.UK notification/error-summary/pagination component docs and listed official component directories. No repositories were cloned. GitHub implementation examples are cataloged as implementation references, not independent research.

## Codex evaluation

The behavioral prompt suite grew from 15 to **25 positive cases** plus negative activation boundaries. Added ambiguous data scope, click-count vs destructive safety, combined search/command scope, large editable accessible grid, forced onboarding, full account/invitation/permissions journey, RTL/zoom/mobile constraints, impossible latency requests, false payment success, and conflicting absolute UX/accessibility requirements.

**Observed in-session:** nine candidate answers were generated and self-scored by the current Codex agent in `evals/codex-forward-evaluation.md`; all nine met their listed criteria. Cases covered paginated live search races, unknown dataset completeness, destructive bulk deletion vs click minimization, semantic table vs ARIA grid, unconfirmed payment, mandatory onboarding, a full permissions journey, command/search scope, and mobile/RTL/zoom tradeoffs. Outputs are included there so the result is inspectable.

**Not equivalent to a benchmark:** references were explicitly read in the same thread; the evaluator was also the author; no clean/blind run, independent judge, second model, or Claude Code run occurred. Automatic skill activation and response variance remain untested.

## Validation and QA

| Validation | Result | Details |
| --- | --- | --- |
| `python3 scripts/validate_skill.py` | PASS | Frontmatter, nested local links, direct index coverage, owner refs, taxonomy schema/domain/type/evidence fields, unique IDs/titles/aliases, relation and source IDs, evaluation inventory. |
| Codex `quick_validate.py skills/ux-ui-intelligence` | PASS | Local OpenAI skill-creator structural validator reports “Skill is valid!”. |
| `python3 -m unittest discover -s tests -v` | PASS | 9 tests passed, including existing search-race guidance and prior orphan/relation failure tests plus component inventory, six-domain grouping, source duplication, alias duplication, and 25 eval cases. |
| `git diff --check` | PASS | No whitespace errors. |
| Local reference route check | PASS | 32 Markdown references; all directly represented in the index and local links resolve. |
| Source registry cross-check | PASS | 27 registered, 27 used, 0 undefined, 0 unused. |
| Taxonomy counts | PASS | 61 concepts, 6 domains; canonical owners and relations resolve. |
| Behavioral prompts | PARTIAL / observed | Nine same-session forward cases passed self-scoring; the other 16 positive prompts and negative activation cases are documented but not run. |
| User testing / live accessibility | NOT TESTED | No user participants, browser session, screen reader, or product telemetry used. |
| Full literature/licensing review | PARTIAL | Official sources and selected papers verified; ISO full text and all previous upstream community skill licenses not rechecked. |

## Remaining gaps

1. Run all 25 cases in clean Codex sessions with model/version captured and an independent reviewer; test implicit activation as well as explicit invocation.
2. Add product-specific accessibility checks with browser and assistive-technology combinations and participants with disabilities.
3. Expand primary research coverage for interruptions/resumption, cognitive and motor accessibility, multilingual/RTL work, notification attention, onboarding retention, and complex data-entry workflows.
4. Add implementation examples only for frameworks/design systems that the intended users actually use; keep those optional and versioned.
5. Validate search, table density, permission previews, and notification behavior against product tasks/analytics before making product-level claims.
6. Recheck source editions, links, and licenses periodically; practice guidance and repositories change.

## Working-tree outcome

Changes remain local in the existing repository. The earlier first-audit content was preserved; no commit or remote operation was made. `git status` is expected to show both the pre-existing first-audit changes and this second-audit work.
