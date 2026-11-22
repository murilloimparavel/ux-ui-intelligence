# Journeys and information architecture

Use this module for task paths, service journeys, content structure, navigation, labels, search, and filters.

## Choose the right model

A **task flow** describes a simple linear sequence. A **user flow** captures choices, branches, system responses, and errors. A **journey map** describes experience across phases or channels. A **service blueprint** adds backstage processes and people. Use the least elaborate artifact that answers the design question.

For nontrivial tasks, include actor and trigger, goal, entry points, decisions, required information, system responses, exits, and recovery. Consider interruption, return, permission, stale state, and repeat use when relevant. Draw important failure paths before polishing the happy path.

## Organize for findability

Group and name information according to users' tasks and vocabulary. Keep terms consistent for the same concept. When findability is uncertain, validate labels and grouping with first-click tasks, card sorting, tree testing, or search-log analysis, as appropriate.

## Search, filters, and sorting

- Search should accept likely terms and useful identifiers, make scope clear, preserve the query when practical, and explain empty results with a path to recovery.
- Suggestions should be relevant and accurate. Never imply a result is available if it will lead to an irrelevant or empty result.
- Use filters only when they help a user refine a task. Keep applied criteria visible, make individual criteria removable, and provide a clear reset when filters accumulate.
- Combine distinct filter categories with AND by default. Values within one multi-select category may use OR when that matches the task.
- Live updates suit small, fast lists. For advanced filter sets or expensive queries, an explicit apply action can prevent distracting refreshes. Preserve draft selections until applied.
- On narrow screens, expose filters in a reachable panel, show active criteria near the results, and preserve the route back to results.
- Sorting changes order rather than membership. Label the active field and direction.

## Search at scale

Choose where filtering runs based on the data actually available to the screen:

- For a small, fully loaded, bounded collection, client-side filtering can be simplest. Make clear that it filters the complete local collection, not just a visible subset.
- For large, paginated, frequently changing, or access-scoped data, search and filters should be applied server-side across the full authorized result set. Validate and allowlist criteria on the server; never treat client parameters as authorization.

For server-backed search:

- Debounce repeated text input only when it reduces unnecessary work without making the search feel delayed. Calibrate the delay from observed request latency, typing behavior, and task urgency. Do not prescribe a universal millisecond value.
- Cancel in-flight requests when possible, or ignore responses whose query/filter key is no longer current. A slower response for an old query must not overwrite newer results.
- Use deterministic sorting with a stable unique tie-breaker so records do not jump or repeat between pages when sort values are equal.
- When search criteria change, reset pagination to the first page. Preserve criteria in the URL when useful for refresh, back/forward navigation, and sharing; keep controls synchronized with URL and server state.
- Preserve current filters while the user adjusts one criterion, and provide an explicit, understandable reset. Keep loading and result feedback visible without blocking input unnecessarily.

Measure before setting performance targets. Track p95 end-to-end result latency for representative searches, redundant or superseded request volume, task completion/success, and search-related errors or abandonment. Compare to a baseline and define acceptance thresholds for the product and task before implementation; do not invent universal cutoffs.

## Cover states

Consider initial, loading, first-use empty, filtered empty, populated, sparse, overflow, partial failure, recoverable error, success, disabled, permission-denied, stale/conflict, and offline/degraded states where they can occur. For every relevant state, make clear what happened and what useful action comes next.
