# Wave 34 design book review

Scope: the eight named book reference files in the pinned `design-squad-sav` snapshot. I read the full files and compared their claims and proposed uses with UXI's design-system workflow, human behavior and cognition, research and validation, and evaluation and validation guidance. Snapshot details below are evidence of what those files contain, not confirmation that they accurately represent the books. All book metadata, source attributions, paraphrases, and numerical claims remain **unverified** because no primary book source was inspected and external validation was excluded.

## Findings by file

### `johnson-designing-with-the-mind.md`

- **Snapshot evidence:** Sections “Memory Limitations” and “Time Constants of Human Response” state working memory as 4 +/- 1 chunks held 6–12 seconds and give 0.1s/1s/10s thresholds. Its application advises making prior-step information visible and setting responsiveness SLAs.
- **Useful addition:** No new principle needed. Its strongest practical prompts (externalize remembered information; make feedback timely) are already covered by UXI cognition's working-memory and feedback prompts, and the design-system workflow already includes feedback, loading, progress, and recovery states. If retained as a book note, label the figures as context-dependent claims and convert them into questions, not universal specifications.
- **UXI comparison:** UXI is clearer and more precise about the limits of inference: cognitive principles are lenses, not proof; inspect the real task, preserve reversibility, and measure before claiming load reduction. The snapshot turns particular numbers into broad SLAs and prescribes confirmation/undo for every feature, without risk/context qualifiers. That is less precise than UXI.

### `kahneman-thinking-fast-slow.md`

- **Snapshot evidence:** It frames interface use as primarily System 1, lists anchoring, loss aversion and WYSIATI, and recommends loss-framed cancellation copy, exposing decision information, and mapping experience peaks and ends.
- **Useful addition:** No direct addition. UXI already asks what competes for attention, what is visible at a decision, and whether users understand consequences; it explicitly prohibits coercive patterns exploiting urgency, confusion, defaults, or social pressure. The loss-framing recommendation should be omitted or rewritten to prioritize clear, balanced consequences and informed choice.
- **UXI comparison:** UXI avoids the snapshot's sweeping claim that interfaces are processed by one “system” by default and treats behavioral models as lenses whose fit needs checking. The snapshot's ethical qualifier is not enough to make loss aversion as a conversion tactic safe or well-scoped. UXI is more cautious and operationally precise.

### `kholmatova-design-systems.md`

- **Snapshot evidence:** It distinguishes functional from perceptual patterns; recommends product-specific, testable principles; and describes pattern docs with purpose, use/non-use, variants, states, accessibility and examples, plus a governance lifecycle.
- **Useful addition:** These are useful prompts for vocabulary and communication, especially perceptual patterns and principle-based decisions. However, they largely overlap UXI's design-system workflow: foundations, semantic tokens, component contracts, states, accessibility, ownership, lifecycle, evidence and governance. Consider at most adding the functional/perceptual distinction as an optional lens where it helps an actual inventory; no required catalog or workshop is warranted.
- **UXI comparison:** UXI is substantially more explicit about evidence, observed/proposed/implemented/validated lifecycle, platform-specific variation, selection by user cost/reuse/risk, and not making a catalog a requirement. The snapshot's six-step process and 4–6-principle workshop are prescriptive without scope or evidence conditions; UXI is clearer and better bounded.

### `kim-org-design-for-design-orgs.md`

- **Snapshot evidence:** It contrasts centralized, embedded and hybrid models; recommends parallel IC/management ladders, recurring critiques/show-and-tell, complementary hiring, and design leadership translating business and design.
- **Useful addition:** No addition to UXI's core design guidance. This is organizational design/DesignOps material, outside the current skill's primary product-interface remit. It could be useful as an optional reference only when a request explicitly concerns design team operating models.
- **UXI comparison:** The snapshot gives a useful set of organizational topics but treats hybrid as a recommendation and asserts relationships (e.g., structure determining quality or ladders retaining talent) without context or evidence in the file. UXI's scoped workflow would require actual constraints, decision owners, evidence and explicit unknowns. The book note is less precise and should not be pulled into ordinary interface work.

### `knapp-sprint.md`

- **Snapshot evidence:** It lays out a five-day Map/Sketch/Decide/Prototype/Test structure, a Decider, Note-and-Vote, a facade prototype, and Friday testing with five users. It says the sprint can replace weeks of discovery and that five participants reveal clear patterns.
- **Useful addition:** The sequence may be a useful optional workshop format when the decision and constraints fit. UXI already covers prototyping, neutral task-based tests, and proportionate method selection, so no core addition is needed. Remove or qualify the claims that a sprint replaces discovery and that five users validate a direction; a workshop or vote is a decision process, not evidence of usability or population preference.
- **UXI comparison:** UXI is much more precise about method choice, recruitment, task success/error/recovery criteria, sample limitations, and separating stakeholder decisions from user evidence. The snapshot conflates a timeboxed workshop with validation and prescribes duration/sample size independent of risk or heterogeneity.

### `krug-dont-make-me-think.md`

- **Snapshot evidence:** It summarizes scanning, satisficing, conventions and the Trunk Test (where am I, what can I do, how did I get here, where is search), and recommends trimming unnecessary copy and testing early.
- **Useful addition:** The Trunk Test is a concise optional expert-review prompt for orientation/navigation, complementing UXI's journey and information-architecture work. It must remain an inspection heuristic, not proof of user difficulty. No other core addition needed.
- **UXI comparison:** UXI asks reviewers to define user/task/surface, walk the journey, record state/recovery, tie findings to impact and confidence, and validate appropriate risks. This gives a clearer evidence path than the snapshot's absolute “if the user needs to think, simplify” heuristic. The snapshot's prescriptive advice to bold keywords/bulletize and its unqualified “3–5 people” test claims are less context-sensitive.

### `krug-rocket-surgery-made-easy.md`

- **Snapshot evidence:** It proposes monthly testing with three participants, loose recruitment, think-aloud sessions, immediate debrief, and choosing three fixes; it claims three users reveal most serious issues and that frequent small testing beats occasional larger studies.
- **Useful addition:** Think-aloud and immediate synthesis are useful techniques when suited to the research question. UXI's research guidance already lists think-aloud/task sessions, separates observation from interpretation, cautions against convenience samples, and rejects fixed participant counts. No additions needed beyond the technique as an option.
- **UXI comparison:** UXI is more precise on recruiting relevant task performers, identifying who is missing, defining success/error/recovery, and avoiding population generalization from small qualitative samples. Snapshot's “anyone available,” “three users,” and fixed monthly cadence are overly broad, especially for heterogeneous or consequential tasks. Prioritize based on observed impact, not automatic top-three voting.

### `mall-design-that-scales.md`

- **Snapshot evidence:** It treats a design system as an internal product with owner/backlog/roadmap/feedback, outlines centralized/federated/hybrid governance, proposes a contribution path and adoption/velocity/consistency metrics, and describes iterative designer-developer “Hot Potato.”
- **Useful addition:** These are useful operational examples that align with UXI's ownership, consumers, lifecycle, adoption/reuse and migration concerns. No core additions needed; optionally use the internal-product framing when organizational ownership is an evidenced gap. Avoid prescribing hybrid governance, weekly office hours, or monthly adoption metrics as defaults.
- **UXI comparison:** UXI is more precise about selecting abstractions based on actual consumers and user cost, including maintenance/adoption/migration cost, marking validation claim-by-claim, and avoiding unsupported frequency/score claims. Snapshot's “hybrid recommended for most” and prescribed metrics lack context, while its warning against vanity output metrics is useful but already consistent with UXI's evidence-based approach.

## Overall assessment

The best reusable material is already substantially represented in UXI: principles and shared language, governance and ownership, behavior/state documentation, cognitive prompts, and task-based usability evaluation. The only narrowly useful optional additions from this batch are the Trunk Test as a navigation inspection prompt and the functional/perceptual-pattern distinction as an inventory lens. The rest is either duplicative, outside the interface skill's scope, or too prescriptive about schedules, sample counts, organizational models, behavioral framing, or numeric cognition claims. Keep any retained material explicitly attributed as an unverified snapshot paraphrase until checked against a primary source.

## Reconciliation with current UXI

No additional rule was added. The functional/perceptual distinction and orientation prompt are already more fully handled by UXI's component contracts, visual foundation, and task-based navigation guidance. Governance models, sprint cadence, stakeholder consensus, and numerical cognitive claims remain optional/context-specific and do not warrant workflow requirements.
