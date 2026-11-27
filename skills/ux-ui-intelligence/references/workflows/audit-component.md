# Audit a component

**Type:** workflow. **Owner:** `UXI-WF-COMPONENT`. **Use when:** reviewing or standardizing a reusable component. **Do not use for:** a one-off element with no plausible reuse.

1. State the component's user-facing purpose and tasks it supports.
2. Inspect existing product usage and identify shared behavior versus legitimate variation.
3. Specify anatomy, content rules, variants, and initial/loading/empty/error/success/disabled/focus/permission/reduced-motion states as relevant.
4. Check keyboard, names/labels, contrast, zoom/reflow, touch, performance, and responsive behavior.
5. Define appropriate and inappropriate use, alternatives, composition limits, and migration/deprecation needs.
6. Identify measures or tasks that can validate usability and adoption; adoption alone is not quality.
7. Record an owner, evidence, confidence, open decisions, and version/review date.

For unavailable actions, prefer native disabled behavior when it fits the interaction. If an action must remain focusable and uses `aria-disabled`, implement and verify blocked activation across keyboard and pointer input as well as its accessible state; `aria-disabled` and `pointer-events: none` alone do not disable all activation paths. Check the product’s intended focus and explanation for the unavailable action.

When auditing iconography, inspect meaning and legibility at actual sizes and in context. Give an icon-only control an accessible name on the control; hide a decorative icon from assistive technology when adjacent text already communicates its meaning. Do not assume that an icon is recognizable without a label or add redundant names to every SVG.

For supported locales, check real translated content and font coverage, localized dates, numbers and input formats, pluralization, text embedded in imagery, and direction-dependent icons where relevant. Test actual content and platform behavior instead of assuming a fixed expansion percentage or mirroring every icon.

For content stress checks, trace representative values to their actual input, schema or API constraints. Where permitted, inspect empty, single-item and large collections, long names, translations, missing or delayed values, and error recovery at supported viewport and zoom settings. Do not manufacture impossible values or expose real private data. Record which states were rendered and which were inferred from code.

**Output:** component contract, state/accessibility checklist, use/avoid guidance, examples, and validation plan. Reuse existing design tokens and implementation conventions.
