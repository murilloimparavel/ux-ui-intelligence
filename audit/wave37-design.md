# Wave 37 design review: industry reference playbooks

Scope: read the eight named files in the pinned `design-squad-sav` snapshot in full (each is 80 lines). Compared their topic and workflow coverage with the installed UX/UI Intelligence (`UXI`) skill, its reference index, and relevant component/foundation references. This is a document-only comparison; no external validation or edits to source/UXI were performed. Sector statistics and factual/regulatory claims below remain unverified.

## Overall assessment

UXI already has stronger cross-domain review discipline than these concise playbooks: it routes by task/component, distinguishes evidence from interpretation and proposal, covers meaningful states, access needs, privacy and recovery, and explicitly prevents claims of user validation or WCAG conformance without suitable evidence. The playbooks are useful as domain reminders, but often prescribe fixed metrics, thresholds, or patterns without conditions or evidence. Most useful additions would be bounded domain workflow prompts, not broad new principles. Mobile-first, enterprise and SaaS have the clearest domain-specific workflow gaps; the rest are mostly covered by existing component routes, with targeted additions worth considering for high-consequence contexts.

## Per-file findings

### `education-design-playbook.md`

- **Source evidence:** Key Concepts 1–5 and Application bullets prioritize explicit learning outcomes, chunked lessons, aligned reinforcement, spaced review, learner progress and captions/transcripts. It proposes 5–10 minute units, spaced intervals, and Bloom's taxonomy.
- **UXI coverage/detail:** UXI human-behavior and research/evaluation guidance supports task and outcome definition, evidence-based review, accessibility and validation. Feedback/onboarding and interaction references cover status and learning-like progress patterns. None is education-specific: they do not supply a learning objective → practice → feedback → retention workflow or distinguish learning evidence from engagement.
- **Decision:** Partial coverage. Consider a small education workflow prompt for specifying the intended skill, practice/feedback, accessible learning materials, and an outcome measure that tests learning rather than activity. Keep chunk length, Bloom taxonomy and repetition schedules as options to validate, not universal rules. Source's claims that microlearning is more effective and accessibility is a legal obligation are unverified here.
- **Transferable domain workflow gap:** Modest, useful for EdTech and educational onboarding; not a general UXI reference priority.

### `enterprise-design-playbook.md`

- **Source evidence:** Key Concepts 1–5 describe admin, power, casual and viewer roles; dense data and bulk/keyboard workflows; admin configuration; org setup through SSO/import/team/permissions/integrations; and audit/export/retention. Application recommends role mapping, density modes, shortcuts, admin console investment and implementation checklists.
- **UXI coverage/detail:** `forms-settings-and-permissions.md` has scoped roles/capabilities, effect, server enforcement and permission states. `collections-and-data-grids.md` gives selection scope, bulk outcomes, keyboard/accessibility and large-data cautions. `feedback-notifications-onboarding.md` supports resumable setup checklists; search supports saved views. Coverage is strong by component, but UXI lacks a cross-component organizational rollout workflow connecting identity, migration, roles, integrations, validation and operational readiness. The source's fixed assumption that 10,000 rows should be fluid and its retention/compliance claims are not evidenced here.
- **Decision:** Partial to strong coverage. Add an optional enterprise implementation workflow only if enterprise work is common: identify admin and end-user tasks, sequence dependencies, show readiness/blockers, verify permissions and migration, and provide recovery/support paths. Do not mandate density modes, shortcuts, or a separate admin product absent task evidence.
- **Transferable domain workflow gap:** Yes, a meaningful cross-component workflow for org onboarding and setup readiness.

### `fintech-design-playbook.md`

- **Source evidence:** Key Concepts 1–5 cover risk-sensitive authentication, precise financial data, KYC/KYB document verification, transaction confirmation/receipt/history/reversibility and plain-language financial terms. Application proposes risk-based security, precision policy, KYC step abandonment measurement, glossary and Brazil-specific Pix patterns.
- **UXI coverage/detail:** UXI covers forms, permissions, error/recovery, privacy, validation, dashboards/charts, auth-adjacent trust and accessibility routes; the index directs to relevant components. It does not package the financial transaction lifecycle (review exact payee/amount/fees, authorize, pending/success/failure, receipt, dispute/reversal) or high-risk identity verification as domain workflows. Source's “always show cents/never round,” “real time,” and security proportionality are too categorical without product, legal, and risk context; claims about Pix and conversion remain unverified.
- **Decision:** Strong generic component coverage, domain workflow gap. Add a bounded high-consequence payment/KYC review checklist only if fintech is in scope, with explicit amount/payee/currency/fees, confirmation proportional to risk, idempotent/retry-safe feedback, status reconciliation, receipt/history, accessible document capture, privacy minimization, and recovery. Exact rules must derive from product constraints and applicable regulation.
- **Transferable domain workflow gap:** Yes for transaction and identity-verification lifecycle; keep it conditional and evidence-led.

### `healthcare-design-playbook.md`

- **Source evidence:** Key Concepts 1–5 focus on vulnerable patient contexts, consent/privacy, accessibility, clinical alert hierarchy and telemedicine preparation/waiting/consultation/follow-up. Application advocates simple language, explicit specific consent, limited actionable alert tiers and elevated accessibility.
- **UXI coverage/detail:** Human behavior explicitly asks for context and evidence rather than invented personas. Evaluation gives accessibility review limits; inputs/forms and feedback/notifications cover validation and alerts; privacy and recovery are shared decision concerns. Missing is a healthcare-specific handoff workflow spanning pre-visit readiness, wait states, consultation, post-visit next steps, and safe escalation. It also lacks clinical safety validation and role distinction for patient vs clinician. Source's blanket WCAG AAA recommendation, legal interpretations, and “simple language saves lives” claim are unverified/categorical.
- **Decision:** Partial coverage. Consider a high-consequence healthcare flow checklist that prompts user role, urgency/escalation path, consent/data scope, accessible/simple-language content, alert actionability, and post-visit comprehension/recovery. Do not hardcode AAA, three alert levels, or medical/legal requirements as universal design rules.
- **Transferable domain workflow gap:** Yes, a conditional safety-centered care-flow review; do not create clinical guidance from the design source alone.

### `marketplace-design-playbook.md`

- **Source evidence:** Key Concepts 1–5 cover distinct buyer/seller tasks, bilateral trust/reviews and disputes, search with facets/location/availability, listing creation, matching/booking/payment. Application calls for dual-sided research, seller tools, search measures and progressive trust signals.
- **UXI coverage/detail:** Search/filtering, collections, dashboards, messaging and trust/behavior foundations cover most component mechanics. UXI's evidence guidance is better calibrated than source's prescriptive use of click-through, conversion, zero-results and GMV. It lacks an explicit two-sided journey and trust lifecycle joining listing quality, discovery, contact/booking, transaction, reciprocal review, disputes and supply health.
- **Decision:** Strong component coverage, useful domain workflow gap. Consider a marketplace journey route that maps both sides independently and checks the handoff/matching points, trust evidence and review/dispute recovery across the transaction. Treat proposed metrics as candidates, establish baselines, and avoid equating clicks or GMV with task quality.
- **Transferable domain workflow gap:** Yes, dual-sided lifecycle and trust/dispute workflow.

### `media-content-design-playbook.md`

- **Source evidence:** Key Concepts 1–5 address discovery/recommendation, reading/video/audio consumption, cards/feeds, monetization/paywalls and retention. Application adds content-rich cards, testing with real content, discovery surfaces, contextual paywall, and consumption metrics.
- **UXI coverage/detail:** Search/browse, card-vs-table, collections, navigation, motion, notifications, cognition and validation routes cover the building blocks. UXI has no dedicated long-form/media consumption workflow that checks real content, playback/reading controls, accessibility alternatives, continuation/offline states, and monetization choice in one pass. Source's specific typography range, recommendation necessity, engagement habit and metric prescriptions are not established as universal facts.
- **Decision:** Mostly covered at component level. A lightweight content-consumption checklist could be useful when reviewing a media product: discovery-to-consumption handoff, representative real content, format controls and accessible alternatives, loading/continuation states, and clear voluntary monetization. Avoid default infinite scroll, streaks, or algorithmic personalization.
- **Transferable domain workflow gap:** Modest; add only as an optional route for media-heavy products.

### `mobile-first-design-playbook.md`

- **Source evidence:** Key Concepts 1–5 cover touch reach/targets, performance, progressive enhancement, navigation and form optimization. Application prescribes starting at 375px, specific web performance thresholds, gestures, offline behavior, and mobile input types.
- **UXI coverage/detail:** UXI requires touch, keyboard, focus, labels, contrast, reflow and reduced motion; search/forms/collections address narrow layouts and recovery; evaluation requires relevant WCAG and AT checks. It does not have a mobile-first workflow that explicitly checks constrained devices/networks, touch reach, keyboard alternatives, browser/platform input, interrupted flows, offline/sync conflict, and responsive enhancement together. Source's default 375px, performance cutoffs and assumed Brazilian usage/device context need validation against the actual audience/platform; FID is also a dated metric name, not treated as current verified guidance here.
- **Decision:** Clear, transferable workflow gap. Add a device/context-aware mobile review checklist, using target devices and real constraints, then check responsive behavior, touch and assistive input, performance budgets chosen for the product, interruption/offline recovery, and parity of core tasks. Avoid fixed device width and universal thresholds.
- **Transferable domain workflow gap:** Yes, broad applicability across product work; likely highest priority of these eight.

### `saas-design-playbook.md`

- **Source evidence:** Key Concepts 1–5 cover trial-to-paid, feature gates, value dashboards, churn/cancellation, and individual-to-team/multi-tenant use. Application proposes aha-moment optimization, contextual upgrades, dashboard audits, honest cancellation and team features.
- **UXI coverage/detail:** Onboarding, dashboards, pricing, forms/permissions, interaction states and behavior ethics provide most underlying patterns. UXI explicitly protects informed choice and rejects coercive patterns, supporting the source's cancellation-sludge warning. It lacks a SaaS lifecycle workflow joining setup, time-to-first-value, ongoing value, plan limits, team adoption and cancellation/portability. Source treats trial expiry, dashboard proof, aha actions, and feature gating as broadly applicable despite varying business models; retention/switching-cost claims are unverified and should not be UX goals by themselves.
- **Decision:** Strong generic coverage with a useful lifecycle gap. Consider an optional SaaS lifecycle review that checks first-value task and support evidence, ongoing value visibility, understandable plan limits, team roles and data export, and a reversible/clear cancellation path. Measure user outcomes and churn only where reliable and contextually meaningful; do not optimize conversion at the expense of user choice.
- **Transferable domain workflow gap:** Yes, cross-stage lifecycle workflow, applicable to subscription products.

## Suggested additions, ranked

1. Mobile-context review route: broad reuse, combines UXI accessibility/state rigor with constrained-device and network checks.
2. Enterprise organization setup and readiness route: connects existing admin, roles, data and onboarding coverage.
3. SaaS lifecycle and cancellation route: extends current component coverage while preserving user control.
4. Marketplace two-sided transaction/trust route: useful, narrower domain.
5. Conditional fintech payment/KYC and healthcare care-flow prompts: high-consequence, should remain explicitly dependent on product and domain expertise.
6. Education learning loop and media consumption route: optional domain prompts; existing general foundations already cover much of the value.

No edits or validation runs were performed. All source statistics, regulatory summaries, and outcome claims should be verified against authoritative, current materials before being used as requirements.

## Reconciliation and incorporation

Added optional design-system family prompts for: (1) mobile contexts spanning target device/input, constrained connectivity, interruption/resume and offline/sync recovery; (2) enterprise organization setup spanning admin/member tasks, identity, roles, imports/integrations, migration/readiness and audit/export; and (3) subscription and marketplace journeys covering plan/billing/cancellation/data portability and the distinct buyer/seller, transaction, trust/dispute paths. These are relevance prompts only, bounded by the product model and actual task. No sector statistics, conversion prescriptions, legal rules, or fixed metrics were imported.

Validation run after the edit: `scripts/validate_skill.py` passed; `git diff --check` passed.
