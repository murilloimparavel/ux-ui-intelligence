# Visual systems and engineering

**Type:** foundation. **Owner:** `UXI-FND-SYSTEMS`. **Applies:** reusable visual and interaction rules, tokens, components, implementation constraints, governance. **Does not apply:** forcing legitimate task or platform differences into uniform variants.

Use this module when creating, auditing, or evolving shared components, visual tokens, interaction conventions, or documentation.

## System boundaries

A design system should make repeated product decisions easier and more consistent. Identify which decisions are shared across product surfaces and which legitimately vary by task or platform. Do not force every difference into a token or a component variant.

Start with repeated user-facing patterns and known inconsistency. Define component purpose, states, content rules, responsive behavior, accessibility expectations, and examples of appropriate use. Include empty, loading, error, disabled, focus, and reduced-motion behavior when applicable.

## Governance and adoption

Keep the system discoverable, owned, and versioned. State contribution and deprecation paths. Prefer small, documented changes with migration guidance over silent breaking changes. Measure whether teams can find, understand, and use the system; adoption alone does not prove quality.

## Audit questions

- Does the component name reflect a user-facing purpose?
- Are variants based on meaningful behavior rather than arbitrary styling combinations?
- Are design tokens and code components aligned?
- Can product teams compose the component without breaking accessibility or responsive behavior?
- Are platform-specific differences intentional and documented?
- Is the documentation sufficient to use the component correctly without reading its implementation?

## Related

See [visual UI](visual-ui.md), [collections and data grids](../components/collections-and-data-grids.md), and [audit a component](../workflows/audit-component.md).
