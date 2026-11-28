# Wave 35 brand squad review

## Scope and method

Reviewed the eight requested files from the pinned source snapshot `work/aiox-source/squads-filtered/brand-squad-sav/`: `config.yaml`, four metrics files, and three registries. Compared them with the current UXI skill and its `brand-to-interface`, `design-system`, `charts-and-dashboards`, `research-and-validation`, and `evaluation-and-validation` references. This is a content review only. No config or experiment was run, and no metric value was treated as observed evidence. The metrics tables are blank templates; their definitions, weights, relationships, and recommended actions are source proposals, not validated facts.

## Per-file findings

### `config.yaml`

- **Evidence:** YAML routes numerous brand tasks to specific agents/frameworks/checklists/templates/registries, including `brand-tracking-analysis` and `brand-equity-valuation-analysis` into `data/metrics/brand-equity-score-history`; touchpoint inventory/migration to `brand-touchpoints-registry`; defaults set `registry_on_completion: true` and `language: pt-BR`; cross-squad copy handoffs are prescribed.
- **Decision:** No UXI addition. This is a squad workflow router, not interface design-system guidance. Do not execute or assume the referenced resources or agents exist in UXI.
- **Comparison:** Much more operationally explicit than UXI on which brand workflow resources to consult, but less precise about evidence status, governance risk, and whether a routed checklist is applicable. UXI already tells users to adapt structured brand configuration to the existing schema and not impose a particular engine; no need to mirror this task taxonomy.

### `data/metrics/brand-equity-score-history.md`

- **Evidence:** Proposes five weighted dimensions (awareness 20%, associations 25%, perceived quality 20%, loyalty 20%, proprietary assets 15%), quarterly blank score history, trend factors, competitor comparison, and investment actions. It does not define scales, normalization, source instruments, sample/population, calculation, uncertainty, or a validated relationship between component indicators and a single score. NPS/retention/share of wallet are bundled under loyalty; fame/uniqueness under assets.
- **Decision:** Do not import the formula or imply a canonical composite brand score. Potential UXI addition: when designing metric dashboards, require provenance/definition and clear aggregation semantics before presenting composite scores. Existing charts guidance already covers units, ranges, baselines, missingness, stale/partial data, and cautions against causal inference.
- **Comparison:** Source is more domain-specific about candidate brand constructs and quarterly competitor tracking. UXI is more precise for interface representation and evidence limits, and appropriately avoids prescriptive brand measurement models.

### `data/metrics/brand-salience-dashboard.md`

- **Evidence:** Defines salience as ease/probability of recall in buying situations, proposes CEP associations, mental penetration, mental market share, network size, share of mind, and asset fame/uniqueness, with generic action rules such as low salience → reach/frequency. Tables contain placeholders only; no operational definitions, survey design, denominators, measurement source, or support for the action rules is provided.
- **Decision:** No new brand metric taxonomy. Helpful narrow addition to UXI dashboard guidance: for domain dashboards, define category-specific measure semantics and make action recommendations conditional on verified interpretation; distinguish diagnostic hypotheses from established causes. Avoid making reach/frequency guidance a design rule.
- **Comparison:** Source supplies a useful domain example of dashboard measures and a connection between metric and potential action, but UXI already gives more precise dashboard usability/accessibility requirements and more defensible handling of uncertainty and causality.

### `data/metrics/brand-tracking-kpis.md`

- **Evidence:** Lists awareness, perception, engagement, and equity KPIs with generic periodicities and blank targets. Metrics mix survey, social listening, search, financial and customer data. Definitions leave ambiguity (e.g., sentiment denominator/source, NPS population, earned media value calculation, CLV window, SOV channel scope); does not specify data quality, privacy, source, or comparability.
- **Decision:** No KPI list addition. Reinforce existing UXI guidance that dashboard design starts with a decision and specifies metric definition, unit, period, baseline, update status, and data limitations. Cadence and “semáforo” are suggestions, not evidence-based defaults.
- **Comparison:** More brand-specific breadth; UXI is clearer about the information a person needs to interpret and act on a measure, plus stale/partial/error/no-permission states and non-color communication.

### `data/metrics/experiments-log.md`

- **Evidence:** Gives an experiment record format (date, hypothesis, primary metric, duration, result, learning, next action), categories spanning messaging, visual, positioning, and channel, and principles asserting one variable, sufficient sample for significance, full documentation, sharing, and guideline conversion. No assignment design, baseline, guardrails, sample-size method, stopping rule, exposure unit, validity threats, or privacy considerations.
- **Decision:** Do not adopt the blanket A/B test categories or principles. UXI already explicitly says not to default to experiments and requires credible randomization/outcome evidence when using controlled tests. A small useful addition only if the UXI research reference lacks it: experiment reports should record assignment/exposure unit, comparison/baseline, duration/stopping rule, sample rationale, guardrails, and uncertainty. Check existing reference coverage before adding; this file itself is not sufficient authority for a method.
- **Comparison:** Source has a more concrete lightweight log schema, but overstates “one variable” and “significance” as universal requirements. UXI gives clearer method selection and avoids making experiments routine.

### `data/registries/brand-claims-registry.md`

- **Evidence:** Proposes a claim registry with claim, type, channel, date, support, and status; calls for pre-publication registration, evidence for functional claims, legal review for comparative claims, and semiannual review. Types include functional, emotional, comparative, purpose; its introductory explanation says all claims should be provable, though emotional examples are not operationally verifiable as phrased.
- **Decision:** No new registry feature for UXI. The brand-to-interface workflow already states to substantiate product claims separately and distinguishes aspirational brand input from proof of capability. For UI copy, keep claims source-linked and approved status explicit where relevant; do not treat emotional claims as exempt from truthful representation or require this registry for a narrow UI task.
- **Comparison:** Source is more explicit about ongoing claim governance and channel traceability. UXI is more precise about avoiding unsupported product claims in interface translation and right-sizing handoff to scope.

### `data/registries/brand-decisions-log.md`

- **Evidence:** Provides a decision table and template capturing context, considered options, final decision, owner, rationale, and later outcome; categories cover strategy, identity, communication, and naming. No lifecycle/status, source evidence, revision, review trigger, or explicit separation of proposed from approved decisions.
- **Decision:** No additional decision-log requirement. UXI design-system workflow already includes decision/change logs with date/revision, decision, evidence, trade-offs, owner, status, and review trigger. Existing brand-to-interface guidance distinguishes approved decisions, proposals, and unknowns.
- **Comparison:** Source is easier to use as a quick brand decision record; UXI is more precise about evidence provenance and lifecycle, especially important when a decision informs shipped UI.

### `data/registries/brand-touchpoints-registry.md`

- **Evidence:** Segments touchpoints into pre-purchase, purchase, and post-purchase; includes channel/owner/consistency score/priority examples and prompts for recognizability, voice consistency, quality, and promise-delivery gap. Recommends prioritizing emotional peaks and last touchpoint using peak-end rule. Scores are blank, with no rubric or observation method; examples are not evidence of actual coverage or ownership.
- **Decision:** Helpful incremental design-system/brand-to-interface addition: when the broader scope warrants a touchpoint inventory, include lifecycle/journey stage, concrete interface surface/state, owner, observed/proposed status, evidence, exception/gap, and migration priority. UXI already asks for relevant routes/states, owners, status, evidence, and prioritization. Avoid fixed 1–10 coherence scoring and do not treat peak-end as a substitute for task impact/evidence.
- **Comparison:** Source provides a practical customer lifecycle checklist and brand-specific audit prompts. UXI is more precise on traceability, actual UI states, unknowns, and prioritization by user impact/dependencies/evidence rather than an unsupported numeric score.

## Cross-file conclusion

The source has useful brand-domain vocabulary and lightweight operational templates, but its metric definitions and prescriptions are mostly underspecified and all measurement fields are placeholders. UXI already has stronger guardrails for evidence, actual interface states, accessibility, metric interpretation, and decision-oriented dashboards. No broad UXI expansion is justified from these eight files. The only candidate refinements are to explicitly call for metric provenance/aggregation definitions in brand dashboards and to ensure a touchpoint handoff maps journey stage to concrete UI state and evidence. Existing UXI references substantially cover both; check for duplication before changing them.
