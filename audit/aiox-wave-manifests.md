# Brand manifests and configuration template

Read the five source files in full from the pinned `aiox-scraping` checkout and compared them with UXI brand-to-interface and design-system workflows. The source files describe squad conventions, not evidence of deployment or user outcomes.

| Squad | File | Decision |
| --- | --- | --- |
| brand-synkra | README.md | Overview of brand strategy, identity and workflows. Existing UXI brand-to-interface route covers applicable outputs; named expert/persona claims are not proof of quality or validation. |
| brand-synkra | config.yaml | AIOS routing and fixed executor/checkpoint rules are runtime-specific. UXI uses scoped task ownership and avoids mandatory stages or tooling. |
| brand-synkra | squad.yaml | Manifest lists agents, tasks and templates; it does not establish that agents ran or outputs were validated. No addition to UXI needed. |
| brand-factory | squad.yaml | Seven-stage Brand Engine pipeline assumes specific generated outputs and paths. UXI limits configuration and touchpoints to the requested scope and existing schema. |
| brand-factory | templates/brand-config-template.ts.tmpl | Concrete TypeScript schema with color, typography, motion, assets and mockups. Existing UXI guidance captures role/state/source mapping and conditional configuration. Fixed counts, generated placeholders and completeness are not evidence of quality or accessibility. |

No template or script was executed and no external expert claims or product behavior were verified.
