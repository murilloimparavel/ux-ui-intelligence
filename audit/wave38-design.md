# Wave 38 design review: psychology references

Scope: read the eight named files in the pinned `design-squad-sav` snapshot in full and compare them with UXI's `human-behavior-and-cognition.md`, `visual-ui.md`, `interaction-and-states.md`, and `workflows/design-system.md`. This is a document-only comparison. No source files or UXI references were edited. Scientific, statistical, and regulatory assertions below are treated as unverified in the absence of primary evidence; this review does not claim research validation.

## Overall assessment

UXI already covers most transferable ideas, with stronger context and evidence controls: cognitive and behavioral models are lenses rather than laws, assumptions are separated from observations, expert inspection is not user validation, and accessibility/state checks are task-specific. The snapshot is readable as a quick concept primer, but often converts plausible effects into universal prescriptions, fixed thresholds, or causal promises. The strongest UXI workflow contribution is already present in the design-system workflow's semantic color/token documentation, theme/state validation, component contracts, and risk-based verification. No new general psychology reference is justified from these eight alone.

Potentially useful, if the team repeatedly needs them, are small optional prompts for (a) visual-salience review on dynamic content, (b) defaults and choice ethics, and (c) emotional tone across consequential states. These should be incorporated into existing workflows rather than become new checklists with fixed scores. Most useful source material is already represented.

## Per-file findings

### `attention-and-perception.md`

- **Source evidence:** “Key Concepts” names pre-attentive attributes, change/inattentional blindness, F/Z scan patterns, visual hierarchy and banner blindness. “Application to Design Squad” recommends one or two highlights per viewport, animation for dynamic updates, F-pattern placement, and avoiding ad-like placements for important messages.
- **UXI comparison:** `foundations/visual-ui.md` already asks for task-driven hierarchy, restrained emphasis, real content, reading order, theme/state review, and realistic task inspection. `human-behavior-and-cognition.md` asks what competes for attention, warns repeated banners/badges can lose salience, and requires hypotheses be checked in context.
- **Disposition:** Mostly covered; do not import the F/Z patterns or “1–2 highlights” as rules. If a recurring gap appears, add a prompt to inspect whether dynamic or high-priority information is noticed during a realistic task, including interruption and repeated exposure.
- **Skill/source clarity and precision:** The source clearly separates concepts from applications, but gives universal-sounding statements (“will be noticed,” “change blindness is real,” standard scan paths) without boundary conditions or evidence. “Animation” is an insufficient default response; UXI's reduced-motion and state guidance should govern.
- **Workflow detail:** No general design-system gap. Existing visual hierarchy review can add “verify important state change is noticed and understandable” where dynamic updates matter; choose accessible, non-motion emphasis suited to user settings.

### `behavioral-design-ethics.md`

- **Source evidence:** “Key Concepts” lists dark-pattern categories, a three-question ethical screen, consent principles, GDPR/LGPD/CCPA/FTC assertions, and vulnerable user considerations. Application suggests a dark-pattern checklist, explicit ethical review for payment/data/cancellation/retention, LGPD checks, and vulnerability assessment.
- **UXI comparison:** `human-behavior-and-cognition.md` explicitly calls for clear consequences, meaningful refusal, and avoidance of patterns exploiting urgency, confusion, defaults, or social pressure. The design-system workflow asks for accessible contracts, privacy/permission behavior, risk-scaled governance, and evidence-linked validation. UXI does not make a general UX reference a legal compliance determination.
- **Disposition:** Retain the ethical intent as already covered. Do not adopt the legal summary or claim specific patterns are unlawful without current authoritative jurisdiction-specific review. Could add a compact ethical decision prompt to existing high-consequence flow reviews if needed.
- **Skill/source clarity and precision:** The pattern examples are understandable. The ethical screen is useful as discussion, not a pass/fail test; “only benefits company = suspicious” and “user uncomfortable if informed = unethical” are not sufficient determinations. Broad statements that named laws regulate particular interface elements or that a checklist ensures compliance are too imprecise.
- **Workflow detail:** Optional improvement to existing design-system / review workflow: record who benefits, information and choices exposed, refusal/cancellation path, affected user groups, and unresolved policy/legal owner. Avoid duplicated “compliance checklists” that imply legal approval.

### `cognitive-load-theory.md`

- **Source evidence:** “Key Concepts” describes intrinsic/extraneous/germane load, a “4 +/- 1 chunks for 6–12 seconds” working-memory limit, chunking, progressive disclosure and split attention. Application advises reducing unnecessary demand, grouping forms and keeping information visible.
- **UXI comparison:** `human-behavior-and-cognition.md` covers memory, externalizing stable context, context, progressive disclosure trade-offs, and explicitly says not to claim load reduction without observing a task. `interaction-and-states.md` addresses nearby labels/errors, preservation, and discoverable optional complexity. The design-system workflow's component contract requires realistic content and states.
- **Disposition:** Strong coverage; retain practical questions, not the numeric capacity/time rule or “default progressive disclosure.” Avoid calling a layout change a cognitive-load reduction without task evidence.
- **Skill/source clarity and precision:** The source is structured and its proximity/chunking examples are actionable. It presents an exact memory bound and seconds interval as general fact, labels germane load as a third category without qualification, and treats interface memory demands as violations. These claims require source and scope; no primary evidence is supplied.
- **Workflow detail:** No new workflow needed. Existing interruption/resumption checks are more operational. If adding anything, inspect whether information must be recalled across steps and test realistic interruption/resumption, already prescribed by UXI.

### `color-psychology-in-ui.md`

- **Source evidence:** “Key Concepts” discusses functional color conventions, cultural variance, color vision, hierarchy and dark mode. Application recommends semantic palettes, secondary cues, WCAG ratios, simulator checks, dark-mode tokens and cultural validation. It states prevalence figures of 8% of men and 0.5% of women.
- **UXI comparison:** `visual-ui.md` directly says not to communicate status by hue alone and requires checking themes and actual states; `workflows/design-system.md` specifies semantic roles, token metadata, theme compatibility and rendered-state validation. UXI also directs conformance claims to normative criteria rather than a palette checklist.
- **Disposition:** Covered. The useful operational material (semantic roles, non-color cues, theme/state checks) is already more clearly captured by UXI. Do not copy prevalence percentages or universal color meanings without primary/contextual evidence.
- **Skill/source clarity and precision:** The source appropriately warns against simplistic color psychology, but then asserts color conventions (“red = error, green = success”) as strong and recommends fixed palette architecture. Conventions vary by product, locale, theme and semantics. Its accessibility ratios are not fully scoped to text, non-text, component boundaries, large text, or exceptions; UXI should remain tied to applicable WCAG text.
- **Workflow detail:** No gap. The existing system workflow covers semantic token roles, contrast constraints, theme matrix, representative consumers and state rendering.

### `decision-making-in-interfaces.md`

- **Source evidence:** “Key Concepts” covers Hick's law, satisficing/maximizing, default bias, the jam study, and decision fatigue. Application recommends option reduction, smart defaults from usage data, ordering decisions, recommendations and undo.
- **UXI comparison:** `human-behavior-and-cognition.md` explicitly treats Hick-Hyman as a model with assumptions; more choices can add work, while collapsing choices may hide options or add steps. `interaction-and-states.md` covers safe defaults, reversibility and recovery. UXI also requires population, denominator, time window and limitations when metrics inform a decision.
- **Disposition:** Mostly covered. Source's choice/default prompts can be used as questions, but avoid “less is better,” “most users are satisficers,” or recommendation-over-choice as universal design rules. A default review should document who it serves and the consequence of accepting it.
- **Skill/source clarity and precision:** Distinguishes concepts and applications, but conflates Hick's decision-time model with satisfaction/choice overload, and cites the jam study without bibliographic detail or limits. “A great majority accepts defaults” and “decision fatigue is real” are unbounded empirical claims here.
- **Workflow detail:** Useful small addition only if defaults are a repeated product risk: make the default, rationale, beneficiary, alternatives, reversibility, and impact of unintended acceptance visible in the decision record. Current UXI already includes reversibility and ethics.

### `emotional-design-principles.md`

- **Source evidence:** “Key Concepts” describes Norman's visceral/behavioral/reflective levels, positive emotion increasing tolerance, microinteractions, anticipation/surprise, and tone calibrated to critical context. Application proposes three-level reviews, emotion maps, microinteraction budgets, and celebration moments.
- **UXI comparison:** `visual-ui.md` connects visual direction to task and says aesthetics alone do not establish usability. `interaction-and-states.md` covers feedback, motion, errors, recovery, sound control and context-appropriate language; `human-behavior-and-cognition.md` includes user context and ethical influence.
- **Disposition:** Partial conceptual coverage, but no need for a mandatory emotion map or “microinteraction budget.” The context-sensitive tone and avoiding delight that competes with consequential tasks are useful prompts for product-specific review.
- **Skill/source clarity and precision:** The three-level framing is clearly presented as Norman's model but no citation details are given. Claims that positive emotion improves tolerance/exploration, initial delight cushions later usability problems, and emotional design improves adoption/recommendation are causal claims without evidence or limits. “Surprise” may conflict with predictability/accessibility.
- **Workflow detail:** At most, include tone and motion review in existing state contract for success, error, payment, and recovery. Respect reduced-motion and user-controlled sound; verify the actual task effect instead of assuming delight improves quality.

### `feedback-loops-psychology.md`

- **Source evidence:** “Key Concepts” divides feedback into immediate, short-term and long-term; asserts goal-gradient motivation, positive/corrective ratio, social feedback. Application specifies <100ms, <1s, <10s thresholds, progress displays, positive/corrective balance and fixed toast/banner color mapping.
- **UXI comparison:** `interaction-and-states.md` provides more precise state semantics (queued, processing, succeeded, failed, unknown, reconciled), truthful asynchronous feedback, persistent records, accessible announcements, retry/recovery and control. It explicitly rejects transient toast/color-only success for durable outcomes.
- **Disposition:** Core feedback idea is covered, and UXI's model is more precise. Reject fixed response-time tiers, a positive/corrective ratio, and rigid mapping of every error to an inline message/toast/banner. Use product/service latency and consequence to choose feedback, and distinguish acknowledgement from confirmed outcome.
- **Skill/source clarity and precision:** Clear taxonomy, but prescriptive thresholds are unsupported and ignore network/service variance, task urgency and whether the system can respond synchronously. “No feedback = broken,” long-term progress motivates, and “more positive than corrective” are overgeneralizations. Reward/streak patterns raise ethical concerns already captured by UXI.
- **Workflow detail:** No system workflow gap. Existing component contracts and asynchronous-state rules specify the needed design and validation. One practical reminder is to test delayed, duplicate, failed and unknown outcomes, already covered.

### `gestalt-principles-deep-dive.md`

- **Source evidence:** “Key Concepts” discusses proximity, similarity, continuity/common fate, closure and figure-ground. Application proposes spacing scales, similarity audits, replacing borders with space, overlay contrast and alignment.
- **UXI comparison:** `visual-ui.md` already uses grouping, proximity, alignment, spacing, color and hierarchy, and warns against adding cards/borders when existing grouping suffices. `interaction-and-states.md` covers overlays through its component references; design-system contracts cover component state/accessibility.
- **Disposition:** Covered. Keep Gestalt terms as explanatory vocabulary, not as evidence that one visual treatment will be understood by all users. Do not impose a numeric spacing scale or a “prefer space over borders” rule outside the current system and content.
- **Skill/source clarity and precision:** The examples are clear, but the summary calls Gestalt the theoretical basis of all layout, omits caveats and does not substantiate claims like spacing as the “most powerful” grouping method. The heading includes common fate but the numbered principles combine it with continuity, and the summary lists six while detail contains five numbered items.
- **Workflow detail:** No meaningful missing design-system procedure. Existing hierarchy review with actual content, states, zoom and responsive layouts is more complete. For overlays, review figure/ground alongside focus, keyboard, dismissal, and contrast, not as a visual-only check.

## Cross-cutting workflow recommendation

No broad workflow addition warranted. If subsequent reviews identify repeated misses, incorporate a short optional “behavioral assumptions” prompt into existing interface/system reviews:

1. Name the design assumption (attention, memory, default, emotion, feedback, grouping) and the concrete decision it affects.
2. State whether it comes from product evidence, a model, convention, or expert hypothesis; leave numerical/cultural/legal claims unresolved until sourced.
3. Check the alternative and affected users, including access needs, errors, interruption and recovery.
4. Define a task-level observation that could disconfirm the assumption; report the method, sample/context, limitations and result narrowly.

This aligns with UXI's existing evidence, validation, ethics, component-contract and design-system governance rather than adding another generic psychology checklist.

## Reconciliation with current UXI

No new psychology checklist was added. Existing foundations already cover attention, memory, defaults, ethics, feedback, emotion, color, Gestalt grouping, and task-based disconfirmation with stronger scope and evidence limits. The brand and component templates likewise remain contextual examples, not approved requirements.
