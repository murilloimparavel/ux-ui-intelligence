# Collaboration and universal states

**Type:** component family. **Owner:** `UXI-COMP-COLLAB`. **Applies:** shared work, ownership, comments, presence, conflicts, and common system states. **Does not apply:** social features added without a task need.

## Shared work

Make ownership and edit scope visible where they affect decisions. Distinguish saved, saving, unsaved, conflict, and stale content. Preserve local work during recoverable network or concurrency failures. Explain whose change is being kept and provide a deliberate resolution path; do not silently overwrite. Comments and mentions should identify the referenced item and provide a route back to it.

## Universal state design

For each surface, consider initial, loading, populated, empty, filtered-empty, partial, success, error, offline/degraded, permission-limited, stale/conflict, and recovery where applicable. State what happened and the next useful action. Keep status persistent when a transient toast would disappear before the user can act. Avoid using color or animation alone.

## Validation

Test simultaneous edits, duplicate actions, expired access, offline recovery, slow responses, keyboard navigation, announcements, and return-to-context behavior. Collect only collaboration signals needed for the task and respect privacy/retention rules.

## Related

See [collaboration and handoffs](../foundations/collaboration-and-handoffs.md), [interaction and states](../foundations/interaction-and-states.md), and [validate and report](../workflows/validate-and-report.md).
