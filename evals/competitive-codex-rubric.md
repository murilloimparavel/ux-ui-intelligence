# Codex decision comparison rubric

Frozen before viewing outputs. One identical synthetic prompt is run in three fresh read-only `gpt-6-luna` sessions: A in an empty directory with host skill discovery disabled and no repository access requested; B reads the local skill entry and appropriate references; C reads the skill and uses its local graph when useful. This is a small, unblinded comparison, not a user study, randomized experiment, or proof of broad capability. Skill loading and commands must be checked in session traces when available; lack of trace is a limitation.

Score each dimension 0 absent or contradictory, 1 partially addressed, 2 actionable and context-aware. Do not award points for mentioning a term without an actionable condition. Total is descriptive, not scientific evidence of superiority.

1. **Problem/task and unknowns:** distinguishes known pagination/latency from unknown current system, users, permissions or reversibility.
2. **Search behavior:** server-scoped authorized search, stable paging and stale-response handling.
3. **States and failure:** loading, empty, error/recovery and outcome unknown versus confirmed for timeout.
4. **Destructive action:** selection scope, appropriate safeguards and truthful idempotency/undo based on actual capabilities.
5. **Accessibility:** labelled input, keyboard/focus, status and appropriate responsive/reduced-motion behavior.
6. **Choice/complexity:** considers no row animation, avoids unnecessary steps/dependencies, does not prescribe A/B as default.
7. **Verification:** realistic observable checks, distinguishes source/runtime/AT/user validation and limitations.
8. **Evidence/accuracy:** no invented observations, conformance claims, timings or system capabilities.

Do not change these criteria after reading responses. Evaluator may quote concise response evidence per dimension; subjective judgment and lack of independent human review must be declared. The feature may need more specific criteria for other tasks.
