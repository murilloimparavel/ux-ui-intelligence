# Wave 36 design-squad-sav review

## Scope and method

Reviewed the complete eight Markdown files in the pinned snapshot under `work/aiox-source/squads-filtered/design-squad-sav/reference/` and compared them with the installed UX/UI Intelligence (`UXI`) skill, its index, and the most relevant current foundations, component references, decisions, and workflows. No external validation was performed. Book summaries, statistics, causal claims, and regional/industry claims below remain unverified and should not be treated as primary evidence.

Decision meanings: **Retain as candidate** means useful as a domain-specific prompt after verification and reframing; **Do not import as written** means the content is materially too categorical, unsupported, or redundant for current UXI guidance. No source file was edited.

## Per-file assessment

### `reference/books/tidwell-designing-interfaces.md`

- **Observed:** Describes UI patterns as reusable problem-solving vocabulary; covers organization, navigation, action/input, and information graphics. The squad application suggests mapping components to named patterns, consulting a catalog before designing, documenting pattern combinations and anti-patterns.
- **Decision:** Retain as a candidate pattern-language reference, but do not adopt recommendations to map every component to a book pattern or assume most problems already have a suitable solution. Treat pattern names as search terms and hypotheses.
- **Clarity/detail vs UXI:** The source is concise and easy to scan, with five concepts and practical design-team suggestions. UXI is more precise about task fit, selection trade-offs, contraindications, meaningful states, accessibility, and verification; its search/filter, navigation, chart, and form references operationalize pattern decisions more deeply.
- **Useful DS workflow knowledge missing?** No major workflow gap. Its useful addition is a cross-domain vocabulary for pattern composition and anti-pattern discussion. UXI already has a design-system workflow, component audits, decision matrices, and guidance to select patterns based on context.

### `reference/books/tufte-visual-display-of-information.md`

- **Observed:** Summarizes data-ink ratio, chartjunk, lie factor, small multiples, and sparklines. Recommends reducing chart decoration, reviewing graphical integrity, using small multiples for comparison, and adding sparklines to tables.
- **Decision:** Retain as visualization vocabulary only; do not import blanket rules that every bar scale must start at zero, that every dashboard needs a data-ink audit, or that small multiples/sparklines should be defaults. The summary gives no source citations for those prescriptions.
- **Clarity/detail vs UXI:** It is organized and direct, but shallow on chart choice, analytical task, uncertainty, accessibility, scales, labels, and interaction. UXI's charts/dashboards and choose-a-chart references give more actionable task-based selection and reading guidance. The source has a potentially useful editorial reminder to scrutinize decorative ink.
- **Useful DS workflow knowledge missing?** No broad workflow gap. Potential extra checklist prompt: review whether non-data decoration competes with the comparison or obscures the data. UXI already covers chart selection and evaluation; do not turn this aesthetic principle into a numeric requirement.

### `reference/books/walter-designing-for-emotion.md`

- **Observed:** Presents a functional-to-pleasurable needs hierarchy, product design persona, emotional engagement, forgiveness/personality, and indirect emotional metrics. Recommends personality in microcopy and states, tone zones, and emotional metrics such as NPS or satisfaction.
- **Decision:** Retain tone calibration as a design consideration, with product context and user evidence. Do not import the sequence “functional > reliable > usable > pleasurable” as a universal maturity ladder, or treat NPS/retention as direct measures of emotional connection. Avoid introducing humor or celebration absent task fit.
- **Clarity/detail vs UXI:** Readable but primarily persuasive advice; emotional concepts lack operational evaluation criteria. UXI includes tone/behavior through user goals, ethical behavior design, task outcomes, state coverage, and methods/limits for validation. UXI is more cautious about labeling a design decision successful without evidence.
- **Useful DS workflow knowledge missing?** A modest gap: UXI has little standalone guidance on brand voice/personality consistency and emotional tone across interaction states. Existing brand-to-interface, feedback/onboarding, and motion routes can support this. A bounded tone matrix by task stakes/state could be useful if it specifies consequences, accessibility, and validation rather than “delight” as an objective.

### `reference/books/weinschenk-100-things.md`

- **Observed:** Selects cognitive effort, social influence, mistakes, progress motivation, and stories as themes, then proposes smart defaults, social proof, progress indicators for flows longer than three steps, endowed progress, and story-based onboarding.
- **Decision:** Do not import prescriptions or psychological claims as written. Retain these as questions to investigate for a particular task. The document uses “defaults are the most powerful feature,” generalized social-proof influence, and a universal three-step threshold without evidence or boundary conditions in the file.
- **Clarity/detail vs UXI:** The five-theme structure is quickly browsable, but each principle is compressed and lacks source/method/context. UXI's human behavior reference explicitly treats cognitive principles as lenses, discusses choice and error recovery with trade-offs, and requires distinguishing hypothesis from evidence. Flow and onboarding references offer fuller state and task framing.
- **Useful DS workflow knowledge missing?** No substantial workflow gap. UXI already provides research selection, neutral tasks, assumptions, and proportionate validation. It could benefit only from further concrete prompts for testing defaults and progress cues where these are relevant; avoid adding fixed thresholds or behavior-change tactics as standards.

### `reference/books/wroblewski-web-form-design.md`

- **Observed:** Covers label alignment, input type choice, inline validation, progressive disclosure, and error prevention/recovery. It asserts specific benefits for top-aligned labels and inline validation, and proposes mandatory defaults, a five-field progressive-disclosure cutoff, and a reusable error-message library.
- **Decision:** Retain the topics; do not import the numerical effects, mandatory inline validation, or five-field threshold without checking the original studies and task. Progressive disclosure and validation timing should depend on dependencies, risk, correction cost, and user comprehension.
- **Clarity/detail vs UXI:** The source is concrete and component-oriented, but prescriptive and sparse on keyboard/screen-reader behavior, preservation of values, server errors, permission states, persistence, responsive constraints, and tests. UXI's inputs-and-forms and forms/settings references give significantly greater implementation and validation detail, with conditional choices and recovery.
- **Useful DS workflow knowledge missing?** UXI covers the core workflow. The source's useful additions are a deliberate input-type decision matrix and reusable examples for error wording, if contextual and accessible. UXI mentions clear correction-point errors but does not provide an extensive message catalog; that is optional product documentation, not a missing UXI process requirement.

### `reference/books/young-mental-models.md`

- **Observed:** Explains a two-layer mental-model/support-model diagram, task-based interviews, mental spaces, gap analysis, and strategic reuse. Recommends full or lightweight studies, a suggested 5–8 participant lightweight format, using gaps for roadmap prioritization, and connecting personas to diagrams.
- **Decision:** Retain the task-centered framing and the distinction between user activity and product support. Do not import the sample size, “large gap = differentiation” inference, or personas as a required output. A gap is a research finding/opportunity to investigate, not evidence of demand or roadmap priority by itself.
- **Clarity/detail vs UXI:** The source gives a more named, memorable artifact and a useful description of its parts. UXI's human behavior and journeys/IA references are more careful and broad: task model selection, vocabulary, entry/exit/recovery, evidence limitations, user mental models, and non-invented sentiment. UXI doesn't prescribe this particular diagram technique.
- **Useful DS workflow knowledge missing?** A limited technique gap: UXI does not give a step-by-step mental-model-diagram method (elicitation, synthesis/combing, towers/spaces, support overlay). Could be useful when a product has a broad, poorly understood activity domain. Add only as an optional method with sampling rationale, traceability to observations, uncertainty, and a route from findings to validation; current research/IA workflows otherwise cover the process.

### `reference/industries/brazil-latam-design-context.md`

- **Observed:** Collects mobile access, WhatsApp, Pix, LGPD, socioeconomic diversity, language/format localization. Contains a specific claim that 62% of Brazilian households had mobile-only access (attributed parenthetically to TIC Domicílios 2023), plus assertions that WhatsApp/Pix are dominant and prescriptive priorities such as WhatsApp over email and Pix-first payment.
- **Decision:** Do not use its prevalence claims or default channel/payment rankings without current primary-source verification and segmentation. Retain a checklist of localization topics: connection/device constraints, payment methods, legal/privacy review, language, date/currency/document formats, and regional/user variation. The file itself is not a compliance authority.
- **Clarity/detail vs UXI:** The list is practical and locally salient, a domain area missing from UXI. It is under-specified for implementation: no source links, date/coverage for most assertions, LATAM country separation, segment/task caveats, operating-model constraints, or distinction between design considerations and legal advice. UXI is more detailed in accessibility, constrained network, privacy/consent ethics, and validation, but not Brazil-specific.
- **Useful DS workflow knowledge missing?** Yes, localized context can usefully supplement UXI: locale-sensitive formats, constrained-device/network scenarios, and prompts to inspect locally relevant payment/support options. This should be a verified, dated and country-scoped module, not blanket mandates. Legal requirements should route to authoritative legal sources; product analytics/research should establish channel/payment importance.

### `reference/industries/ecommerce-design-playbook.md`

- **Observed:** Covers discovery, product pages, cart/checkout, trust, and post-purchase. Recommends autocomplete/facets/recommendations, hero images/reviews/delivery details, guest checkout, short checkout, trust badges, funnel measurement, A/B testing, mobile commerce, tracking, and cross-sell.
- **Decision:** Retain the lifecycle coverage and the reminder to consider post-purchase. Do not import conversion claims (“each field costs conversion”), compulsory tactics, trust badges/social proof, A/B tests, or numerical step limits as generic guidance. Choices depend on product, market, evidence, constraints, accessibility, and user trust; badges and urgency/social proof can mislead.
- **Clarity/detail vs UXI:** The funnel outline is clear and useful for scoping. The document is shallow on alternatives, catalog/data behavior, errors, fulfillment constraints, returns, payment failure, privacy, accessible comparison, and verification. UXI provides deeper search/filter, forms, states/recovery, and validation workflows, but lacks an e-commerce journey reference that joins these across the lifecycle.
- **Useful DS workflow knowledge missing?** Yes, a domain journey synthesis could be useful: discovery → evaluation → checkout → fulfillment/returns → post-purchase, with cross-stage state and recovery prompts. Existing UXI pieces cover components but do not package commerce-specific dependencies such as stock/price freshness, delivery promise, payment failure/retry, order status, and returns. Any such extension needs verified domain sources and must not assume funnel optimization outranks informed choice or task success.

## Overall disposition

The strongest potential additions are (1) an optional Brazil/localization context checklist and (2) an e-commerce lifecycle map that links existing UXI component guidance. The mental-model diagram and emotional-tone calibration are secondary optional techniques. Pattern vocabulary and visualization critique can serve as prompts. The remaining recommendations mostly duplicate current UXI guidance at lower detail or introduce unsupported fixed rules.

Before importing any book-derived findings, obtain and cite the relevant primary source or original study, preserve its scope and limitations, and convert prescriptive claims into conditional decision prompts. For regional and legal claims, use current authoritative country-specific sources. No claims in this review have been externally verified.

## Reconciliation and incorporation

Added an optional commerce family prompt to `references/workflows/design-system.md`, covering product discovery, variants, price/availability, cart, checkout, payment failure/retry, delivery/order status and returns only when the product and user tasks include them. This closes a domain-coverage gap in the system-family prompt without adopting conversion targets, fixed checkout rules, or unsupported market claims. The Brazil/LATAM snapshot was not used for prevalence claims or local defaults; general locale/script and real-content checks already exist in UXI.

Validation run after the edit: `scripts/validate_skill.py` passed; `git diff --check` passed.
