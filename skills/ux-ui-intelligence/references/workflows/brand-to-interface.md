# Brand identity to interface

Use when the user explicitly asks to create or apply brand guidelines, a brand book, or translate an existing identity into a digital product. For a focused UI change, use the existing identity and stay within the requested scope.

## Establish the inputs

Inspect existing brand assets, positioning, audience, voice, product patterns and constraints. Distinguish approved decisions from proposals and unknowns. Research and competitive comparisons inform hypotheses; do not invent customer evidence or promise trademark availability. Distinguish approved core identity from elements intended to vary by market or channel. Brand architecture can inform how products and brands are identified, but does not determine how users find tasks and content. Treat aspirational vision and personality as design inputs, not proof of current capabilities, user needs or usability; substantiate product claims separately.

## Build or review the identity

When a brand book is requested, select the relevant sections: purpose and positioning, logo variants and clear space, colors and values, typography and licensing, imagery and illustration, voice and tone, examples of correct and incorrect use, and ownership and version history. Include approved asset locations, the intended use and relevant sizes and formats when those are available. A brand book can be concise when the assignment is narrow. Evaluate logo applications at relevant actual sizes, on light and dark surfaces, and in monochrome; claims of distinctiveness or memorability need suitable research, not arbitrary scoring. When a product decision depends on whether an asset is recognized and correctly attributed, measure recognition and attribution separately; if testing associations, capture spontaneous responses before showing prompted options. Define the relevant population and context, and report method limits.

## Translate to product decisions

Map approved brand colors and typography into primitive and semantic tokens used by the existing product. Specify their purpose, themes, states, ownership and source; do not assume every brand color is accessible for text. Check rendered foreground and background combinations, focus indicators and interaction states against applicable accessibility requirements. Map voice into actual product messages, errors and labels, with clarity and user control taking priority over personality. Show how tone changes across relevant contexts such as onboarding, success, permission denial, error, recovery and support; use concrete examples and a vocabulary guide where they help writers make decisions. Do not invent user language or force a fixed number of voice traits.

For multiple brands or themes, identify shared semantic roles and deliberate brand-specific differences, then check actual component states and foreground/background pairs in each supported combination. Record missing role mappings, asset or font constraints, and whether switching is required; avoid assuming every brand must share all components or that runtime switching is needed.

For a cross-team handoff, use a lightweight mapping where it resolves ambiguity: approved brand decision or asset → semantic role → token or asset reference → consuming component and state → source and owner → observed, proposed, implemented or validated status. Link the actual evidence and record unmapped or conflicting uses. Verify font licensing, supported scripts, fallback behavior, and real rendering when relevant; specify print formats or color profiles only for print deliverables.

If a structured brand configuration is useful, adapt it to the existing schema and stack; avoid imposing a particular Brand Engine or generating code the user did not request. Record unresolved conflicts between brand expression, usability, accessibility and technical constraints, and propose options for decision.

## Handoff and evolution

Connect brand guidelines to token sources, component documentation and relevant examples. For maintained guidelines, identify the current approved version and accessible asset location, record meaningful changes, and tell affected consumers where to find updates and ask questions. Define who approves changes, how changes reach design and code, and how affected consumers are informed when the scope warrants it. For a broader initiative, inventory relevant touchpoints and owners, compare current and proposed visual and verbal identity, and prioritize migration by user impact, dependencies, effort and available evidence. Track status, exceptions, checks and unresolved decisions per touchpoint. Compare positioning, voice, identity and representative applications for contradictions, and explain concrete mismatches instead of relying on a numerical coherence score. Validate representative applications and identify untested states and assumptions.
