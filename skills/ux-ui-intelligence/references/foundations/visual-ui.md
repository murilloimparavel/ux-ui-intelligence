# Visual UI

**Type:** foundation. **Owner:** `UXI-FND-VISUAL`. **Applies:** hierarchy, composition, typography, density, responsive presentation. **Does not apply:** evaluating usability from aesthetics alone.

Use this module for hierarchy, composition, typography, density, responsive screens, and component presentation.

## Establish hierarchy

Start with the purpose of the specific surface: a marketing page may need to explain and persuade, an operations screen must support accurate repeated work, and a reading surface prioritizes comprehension. The same product can contain several such surfaces. Choose the visual direction from the actual content, audience, brand and current interface; reuse the existing system for an incremental refinement. Treat visual reference libraries and anti-pattern checklists as starting hypotheses, not universal recipes or evidence that a task became easier.

For a new surface or a requested broad redesign with an open brief, a short visual direction can connect task, observed product identity, content hierarchy, typography, color and composition, plus uncertainties and how to inspect the result. Keep it proportional: an existing settings-page adjustment can use the current components without a separate art-direction artifact. A marketing hero may need a distinct visual hypothesis; an administration table may need density and scanability first. Validate with realistic content at supported sizes, not aesthetic preference alone.

Make the reading order and primary action apparent through grouping, alignment, spacing, typography, contrast, and restrained emphasis. Every visual distinction should help people scan, compare, understand state, or act. Avoid decorative noise that competes with task-critical information.

Check realistic content: long names, localized dates, missing values, large counts, multi-line labels, and dense data. Ensure important information does not disappear at narrow widths or high zoom. An icon-only action needs an accessible name and a sufficiently familiar visual meaning.

Review type hierarchy and reading order with the longest likely labels, translated content, user text scaling, and narrow reflow. Check whether headings and alignment still expose grouping, whether numbers and units remain comparable, and whether keyboard/screen-reader order follows the visual task order. Localization can change line breaks and control size; RTL can change directional relationships. Treat line length, font size, and density as context-dependent variables to inspect, not universal pixel rules.

Use grouping, proximity, alignment, size, weight, and color as a coherent hierarchy. Color contrast and semantic color must hold across themes and states; don't communicate status through hue alone. Distinguish density choices from information deletion: compact layouts can suit expert high-frequency work when labels, spacing, and targets remain usable. Do not add cards, borders, badges, or section headings when grouping and text already communicate the relationship.

### Calibrate hierarchy to the work

Make hierarchy follow the user's next decision, not a default template. In an operations surface, bring current state, exceptions, identifiers, consequences, and the next safe action into the scan path; keep repeated records aligned so changes and outliers are easy to compare. In a reading surface, make the argument or topic structure, continuity, and supporting detail easier to follow; avoid giving every paragraph or metadata item the visual force of an alert. In marketing, lead with the audience's question, value, evidence, and a clear next step; expressive imagery and display type can support that story but should not obscure terms, product facts, or the action. When one surface serves more than one mode, preserve a shared system while letting the task determine the order and emphasis.

Inspect the hierarchy with a realistic task: can a person identify what changed, what needs attention, and what they can do next without mistaking decoration or a secondary metric for the priority? For reading, can they distinguish sections and resume their place? For marketing, can they understand the offer and its conditions before acting? If not, adjust grouping, labels, sequence, or emphasis and review again with representative content. For genuinely time-critical, multidimensional views, a systematic review of visualization literature offers a useful starting point for organizing and integrating core information for rapid overview. Its proposed guidance is specific to holistic visualizations in time-critical settings, especially healthcare. The authors describe iterative application and evaluation of the guidance as future work; do not generalize it into a rule that every dashboard should compress everything into one view. ([JMIR systematic review](https://www.jmir.org/2024/1/e58088/))

### Keep density legible and complete

Choose density from the work pattern and consequence of error. Repeated expert operations may benefit from compact rows and persistent comparison; exploratory or infrequent work may need more explanation and separation; reading usually benefits from uninterrupted text; a campaign page may need more space around a small number of claims. Compare a compact and a more spacious treatment using the same real task and data. Look for scan speed and comparison, but also missed labels, ambiguous units, hidden exceptions, cramped controls, and loss of context. Tighten redundant decoration and repeated framing before shrinking essential text or removing columns. If a narrow view cannot show everything at once, make the remaining information discoverable through an explicit, understandable continuation such as horizontal exploration or a detail view, and preserve the identity and context needed to interpret it. Critical data and actions should not vanish silently at a breakpoint.

### Check type under real content and change

Check long translated labels and mixed-script text at narrow widths and supported text zoom. Confirm wrapping does not detach values from labels or units, obscure actions, or create misleading comparisons; verify RTL punctuation, alignment, and adjacent icon placement with actual content. Watch for clipping or overlap when fallback fonts change line breaks, and let content reflow instead of relying on fixed line counts.

### Review theme and state as content

Inspect light and dark themes with the same real content and states. Check primary and secondary text, muted labels, links, controls, selected and focused items, disabled states, validation, warnings, and charts against their actual backgrounds. Confirm that boundaries and focus remain visible when neighboring surfaces have similar tones, and that status still has a text, shape, icon, or pattern cue when color perception or theme changes. Do not infer quality from swapping token values alone: dark surfaces can change the perceived prominence of saturated accents, subtle borders, shadows, and large color areas. Compare the rendered interface in both themes and in ordinary, selected, error, warning, and success states; adjust semantic tokens or emphasis where one state becomes hard to distinguish or dominates the page.

The W3C visual-design curriculum is a useful design checklist for adaptable color, grouping, orientation cues, user-controlled text and spacing, flexible layouts, and reducing distracting decoration. It is instructional material, not a substitute for checking the applicable accessibility requirements or evaluating the interface with its users. ([W3C WAI Visual Design](https://www.w3.org/WAI/curricula/designer-modules/visual-design/))

## Choose patterns in context

Choose a component based on the task, number and type of options, frequency, risk, and device. Prefer established platform and product conventions when they help recognition. Use tables for comparison and scanning when columns remain meaningful; use cards or stacked layouts when the content relationship needs more room. Preserve equivalent information and actions across breakpoints.

For data-dense work, prioritize consistent row structure, readable alignment, visible column labels, sorting/filter state, pagination context, and reachable row actions. Do not compress text until it becomes hard to scan.

## Responsive review

When a rendered interface is available, inspect the actual result at representative supported sizes and states, including realistic long/localized content, keyboard focus and reduced motion. Record the viewport, environment and evidence; a source-only review or screenshot cannot verify every interaction. If rendering is unavailable, report that limitation rather than claiming a visual pass.

Check the smallest supported viewport, touch use, keyboard and zoom reflow, sticky regions, virtual keyboard overlap, and content that wraps. Do not assume desktop layouts simply shrink into mobile. Keep primary actions reachable without obscuring content or focus.

Check reflow at 320 CSS pixels where applicable, 200% text zoom, browser zoom, RTL, long translated content, forced colors/high contrast, and orientation changes. Adapt information priority and interaction pattern by task; don't arbitrarily remove data/actions to fit a breakpoint. Avoid sticky elements that obscure focus, error messages, or virtual keyboards.

Follow the current design tokens and component library. Treat aesthetic judgments as proposals to compare and validate, not as evidence of usability by themselves.

## Related

For dense tables, compare the same real task at supported widths: preserve column labels and row identity, allow meaningful horizontal exploration or a detail view, and keep the active cell and focus visible. Check visual order against DOM reading and keyboard order; do not hide critical actions merely to remove scrolling. Validate with realistic long values, RTL, text resizing, and forced colors rather than judging a single polished screenshot.

See [visual systems and engineering](visual-systems-and-engineering.md), [collections and data grids](../components/collections-and-data-grids.md), and [review interface](../workflows/review-interface.md).
