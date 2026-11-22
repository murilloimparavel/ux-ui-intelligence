# Human behavior and cognition

Use this module when user goals, cognition, physical context, accessibility needs, or behavioral assumptions could change the design decision.

**Type:** foundation. **Owner:** `UXI-FND-HUMAN`. **Applies:** interpreting goals, mental models, attention, memory, perception, and context. **Does not apply:** diagnosing or generalizing an individual from a heuristic or demographic label.

## Frame the task

Describe the user group based on evidence, the goal in their words where available, the context and constraints, the success condition, and the uncertainties. If details are missing, label assumptions rather than inventing personas or needs.

Look for the user's mental model: what objects they believe exist, how they think those objects relate, what they expect after an action, and how they recognize success. Explore it through prediction questions, think-aloud tasks, contextual observation, or vocabulary/card-sorting work when suitable. Misunderstanding may come from a mismatch in terminology, grouping, sequence, visibility, or system feedback. Treat these as hypotheses to check.

## Choose proportionate methods

- Inspect prior research, support reports, product behavior, and analytics when accessible and authorized.
- Use contextual inquiry or interviews to understand goals, language, constraints, and workarounds.
- Use task-based usability sessions to observe completion, hesitation, mistakes, and recovery.
- Use surveys for questions that need breadth, not as a substitute for observing behavior.
- Use analytics for frequency and funnel patterns while checking instrumentation, sample, and missing events.
- Use expert review to identify plausible risks when direct user evidence is unavailable; label it as expert inspection.

For each finding, identify the method and evidence, explain the interpretation separately, state limitations, and set confidence. Small qualitative studies reveal interaction problems but do not establish their population prevalence.

## Cognitive principles as questions

Cognitive load, memory, attention, perception, feedback, mapping, signifiers, and choice can help shape a review. Ask what information must be remembered, what competes for attention, how a control signals its effect, and whether feedback makes system state clear. Avoid reducing people to a single “law” or importing lab results without checking task and context.

Use behavior design ethically. Make consequences clear, allow meaningful refusal, and avoid dark patterns that exploit urgency, confusion, defaults, or social pressure.

Consider physical, social, language, device, environmental, and situational context. Treat disability access as a design requirement and recognize that needs vary across people and situations. Do not infer an individual's abilities or preferences from a category.

### Use models as lenses, not shortcuts

- **Recognition and memory:** can the user recognize relevant options or must they recall a code/name? Search, recent items, and visible context can help, but each adds maintenance and privacy costs.
- **Attention and signal:** does emphasis help distinguish the next action, or add competing alerts? Repeated banners and badges can lose salience.
- **Choice and decision time:** more choices can increase search/decision work in some tasks, but collapsing choices can hide useful options or make the path longer. Selection-set structure and familiarity matter. Treat Hick-Hyman law as a model with assumptions, not a mandate to remove options.
- **Feedback and mapping:** can the user predict what the control affects and confirm the system registered the action?
- **Cognitive load:** identify information the user must hold in working memory, externalize stable context, and remove irrelevant steps. Do not claim a cognitive-load reduction without observing the task.
- **Error and recovery:** prevent high-cost slips where possible; preserve reversibility and a path to recover from understandable mistakes.

### Human factors and inclusive context

Separate knowledge of the task from knowledge of the interface. Novices may need labels and examples; experts may benefit from shortcuts, but essential tasks still require a visible route. Validate shortcuts and adaptive behavior rather than assuming expertise. Consider permanent, temporary, and situational access needs, language proficiency, motor accuracy, low vision, cognitive variation, interruptions, assistive technology, and constrained networks. Avoid turning any disability or age category into a uniform persona.

For cognitive and learning accessibility, use the W3C [Making Content Usable](https://www.w3.org/TR/coga-usable/) note as supplemental pattern guidance beyond WCAG, not as a conformance standard. Treat its examples as prompts to test clear purpose, predictable behavior, support for errors and memory, and understandable language with people facing the relevant barriers. A pattern example is not population evidence; check whether it helps in this product and task.

## Plan validation

When a task is interrupted, observe what information people must reconstruct: current step, record identity, unsaved input, and the next action. Preserve a recoverable draft and visible context where authorized; do not infer that a warning or automatic resume is always useful. Compare task resumption, mistaken record selection, and recovery with realistic interruption scenarios. Treat distraction and memory explanations as hypotheses, not diagnoses. W3C's [cognitive accessibility guidance](https://www.w3.org/WAI/WCAG2/supplemental/objectives/o5-user-focus/) is supplemental, not a WCAG success criterion.

Write neutral tasks that describe a goal without telling participants which control to use. Define observable success, failure, recovery, and the evidence to collect. Test the riskiest assumption with the smallest credible method. State how evidence could change the design.

## Related

See [research and validation](research-and-validation.md), [journeys and information architecture](journeys-and-information-architecture.md), and the [validate and report workflow](../workflows/validate-and-report.md).
