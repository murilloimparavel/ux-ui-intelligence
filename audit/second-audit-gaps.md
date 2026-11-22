# Second audit gaps and coverage

Date: 2026-11-22. This pass is a practical knowledge audit, not a systematic review of HCI literature.

## Six domain audit

| Domain | Starting coverage | Pass additions | Coverage after pass | Remaining gap |
| --- | --- | --- | --- | --- |
| Human factors and cognition | Mental models, basic cognitive questions, ethical behavior | Recognition vs recall, attention, choice tradeoffs, expertise, memory, inclusive/situational context; research limits around laws | **Good foundation / partial** | Needs deeper primary sources for neurodivergence, multilingual use, motor/cognitive accessibility, and interruption recovery. |
| Journeys and IA | Flow/journey/blueprint definitions, labels, search, states | Task/service distinction, visible entry/exit, interruption/resume, validated taxonomy vs org chart, avoid forced steps | **Good foundation / partial** | Service-specific methods and evidence for cross-channel journeys remain task-dependent. |
| Interaction and components | Action/feedback/error/recovery, broad component families | Inputs, combobox/select semantics, triage/composer, tables/grids, menus/command palette, notification and onboarding patterns, permission states | **Broad practical coverage / partial** | Platform-specific implementation details vary; live concurrency and custom widget support need testing. |
| Visual UI and systems | Hierarchy, tokens, responsive review | Density/priority tradeoffs, no unnecessary card/section/chrome, RTL/320 CSS px/200% zoom/forced colors checks, table/grid visual implications | **Good foundation / partial** | No prescriptive token/type scale or product-specific visual standards, intentionally. |
| Motion design | Purpose, reduced motion, performance | Frequent search/filter use cases, no-motion contrast examples, layout-shift and moving-data concerns | **Good decision support / partial** | No universal durations/easing or library-specific recipes; implementation must follow project motion system. |
| Evaluation, accessibility, research operations | Heuristic review, research method limitations | Sampling, research ethics, task metrics and false-speed tradeoff, APG patterns, W3C 2.2 focus visibility and reflow references | **Improved / partial** | No full WCAG audit checklist, screen-reader test matrix, or user study was executed in this pass. |

## Component inventory

Coverage status describes actionable guidance in this skill, not completeness of a production design system.

| Surface requested | Canonical reference | Included variants/patterns | Status |
| --- | --- | --- | --- |
| Inbox | `components/inbox-and-messaging.md` | Shared inbox, support/case queue, notification inbox, list/detail split, assignment, snooze, bulk actions | Partial, strong workflow starting point |
| Messaging | same | Thread, composer, drafts, attachments, send/fail/retry/offline, delivery/read state, duplicates | Partial, no platform-specific messaging contract |
| Search | `components/search-and-filtering.md` | Inline search, autocomplete, quick switcher, scope, normalization, ranking, privacy | Good practical coverage |
| Filters | same | Facets, advanced builder, chips, saved view, AND/OR, apply/reset, URL state | Good practical coverage, product-specific filter semantics remain |
| Forms | `components/inputs-and-forms.md`; `components/forms-settings-and-permissions.md` | Data minimization, grouping, validation, staged submission, errors, recovery | Good practical coverage |
| Inputs | `components/inputs-and-forms.md` | Text, number, date, select, checkbox, radio, switch, file, textarea, combobox | Partial, no framework-specific code snippets by design |
| Navigation | `components/navigation-menus-and-command.md` | Breadcrumb, tabs, accordion, nav links, skip link, menu button, context menu | Good pattern distinctions, partial platform specifics |
| Menus | same | Destination navigation vs command menu, composite keyboard behavior, context actions | Good decision guidance |
| Overlays/dialogs | `components/navigation-and-overlays.md`; matrix | Menu, popover, dialog, drawer, page, focus/dismiss/return | Good basic coverage, nested overlay matrix not exhaustively tested |
| Cards/lists | `components/collections-and-data-grids.md`; matrix | Recognition vs comparison, list, card, responsive hybrid | Partial; no visual anatomy catalog |
| Tables/data grids | same | Semantic table vs composite grid, sort, selection scope, expansion, virtualization, pagination | Good caution/technical distinction, implementation compatibility not tested |
| Dashboards/charts | `components/charts-and-dashboards.md`; matrix | Decision-first chart choice, bar/line/part-to-whole/table, zero vs missing, scale | Partial; no full statistical visualization catalog |
| Settings/permissions | `components/forms-settings-and-permissions.md` | Scope, consequence, role/capability, server authorization, save/conflict | Partial; no domain role model |
| Onboarding | `components/feedback-notifications-onboarding.md` | Just-in-time, checklist, coach mark, tour, empty state, no-extra-layer choice | Partial; no longitudinal retention evidence |
| Feedback/notifications | same | Inline status, error summary, toast/snackbar, banner, confirmation, progress | Good distinctions, platform announcement behavior must be verified |
| Command palette | `components/navigation-menus-and-command.md`; search reference | Scope, grouping, permission/no-match, keyboard, shortcut, destructive action boundary | Partial, no one canonical interoperable implementation standard |
| Collaborative interfaces | `components/collaboration-and-universal-states.md`; inbox | Ownership, stale/conflict, offline, draft preservation, concurrent updates | Partial; no CRDT/locking product design or sync protocols |

## Taxonomy review

Taxonomy expanded from 28 to 61 stable IDs: 9 foundations, 10 component families, 8 decision matrices, 4 workflows, and 30 pattern records. Stable IDs retain their prefix (`FND`, `COMP`, `DEC`, `WF`, `PAT`). Each concept has canonical owner/reference, six-domain grouping, aliases, relation IDs, source IDs, evidence level, definition, lifecycle status, and review date. The validator rejects duplicate IDs, canonical titles, and aliases across concepts. A starting alias collision (`form validation`) was resolved by keeping that alias on the input/validation concept rather than duplicating it on the broader forms/settings family.

## Research coverage and source limitations

Sources added from W3C WAI-ARIA APG, GOV.UK Design System, IBM Carbon, Adobe Spectrum metadata, and two research works. `gh` was used with public repository/API queries and contents endpoints only; no repository was cloned. A broad `gh search repos` query returned mostly community projects, which were not treated as authoritative evidence. Source notes distinguish standards, practice guidance, implementation examples, and empirical research.

The CHI 2007 menu study uses a specific predictive model and four menu designs; it supports considering visual search, target acquisition, and expertise, not an absolute menu hierarchy rule. The 2023 multi-list recommender paper reports mixed choice-difficulty/satisfaction findings in food recommendation tasks; it argues against simplistic “more choices always overload” or “grouping always helps” claims. These are narrowly scoped studies, not transferable prevalence estimates. Official design systems describe their own contexts, not universal rules. ISO full text was not acquired.
