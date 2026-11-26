# Future real Codex evaluation protocol

Status: protocol prepared; **no behavioral Codex runs have been executed**.

Use this protocol only in the later evaluation stage after the current recovery passes deterministic QA and independent Luna review. The purpose is to compare routing and decision quality in real Codex sessions, not to optimize a single retrieval score.

## Entry criteria

- The recovered/reconstructed diff has been reviewed and the deterministic repository checks pass.
- The evaluator uses only GPT-6 Luna subagents for independent review, if subagents are available. Record the exact model confirmation; otherwise mark independent Luna evaluation `NOT TESTED` and do not substitute another model.
- EVAL-01..52 and their expected routes/criteria are frozen before execution. Any rubric change must be dated and justified before looking at the affected outputs.
- Use clean sessions and record Codex version, model, skill availability/activation, prompt, loaded references when observable, response, timestamp, and evaluator notes. Do not include secrets or customer data.
- Do not claim blind evaluation unless the evaluator was actually blinded to condition and authorship.

## Conditions

Run a balanced subset first, then broaden only if the recording process works:

1. **Normal Codex routing:** skill available under its normal description and instructions.
2. **Explicit skill context:** same task with the skill explicitly selected, when that is a supported and meaningful host condition.
3. **Graph-assisted retrieval:** only for cases requiring multiple concepts; record the exact query and retrieved references. Do not force graph use for a direct one-reference task.

A no-skill comparison is optional and must be clearly labeled as a separate exploratory condition. Keep prompts equivalent across conditions and avoid using outputs from one session as context in another.

## Case selection

Start with a small, preregistered set spanning:

- Positive routing: EVAL-43, EVAL-45, EVAL-48.
- Ambiguous routing: EVAL-44.
- Negative routing: EVAL-46, EVAL-47, EVAL-52.
- Visual scope and existing identity: EVAL-40, EVAL-41, EVAL-49, EVAL-50.
- Evidence and rendered verification boundaries: EVAL-42.
- Graph precision: EVAL-48, paired with a query requiring a direct reference fallback.

Do not present this selection as comprehensive coverage of all 52 cases. Expand to other cases after the first batch is recorded without changing their criteria post hoc.

## Per-run record

For each run, record:

- Case ID and condition.
- Host/model/version and date.
- Whether the skill activated; evidence of activation if observable.
- Loaded files/references, exact graph query and returned candidates if observable.
- Response transcript or a privacy-safe excerpt sufficient to grade.
- Criterion-by-criterion result: `PASS`, `PARTIAL`, `FAIL`, `NOT TESTED`.
- Concrete evidence and evaluator rationale.
- Any confound, unavailable instrumentation, or deviation.

Do not infer activation solely because the answer is good, or infer a retrieval path when the host does not expose it.

## Independent Luna review

After runs are frozen, ask an independent GPT-6 Luna reviewer who did not author the changes to assess a sanitized packet containing the frozen rubric and outputs. Request located evidence, disagreements, severity, and confidence. The reviewer should not change the expected criteria after seeing outputs. Record model identity and whether the review was truly independent. The root evaluator resolves findings and reports disagreements rather than hiding them.

## Decision rubric

Evaluate separately:

1. Routing precision and missed in-scope tasks.
2. Relevance and economy of retrieved knowledge.
3. Context sensitivity and handling of ambiguity.
4. Appropriate use of alternatives, contraindications, and uncertainty.
5. Interaction states, errors, and recovery.
6. Accessibility and responsive considerations appropriate to the task.
7. Evidence honesty: source review, rendered inspection, automation, assistive technology, and user research are not conflated.
8. Avoidance of needless UI, animation, steps, and unsupported prescriptions.

A response does not pass merely for mentioning many principles. Grade whether the recommendation fits the task and context, gives a workable next step, and states what was not verified.

## Stop and reporting rules

- Stop and fix reproducible critical routing or safety defects before expanding the run set.
- Preserve all raw run records and record rubric changes; do not silently replace failed outputs.
- Report observed results separately from hypotheses and static QA.
- No browser/app launch, production access, external publication, commit, or push is implied by this protocol.
