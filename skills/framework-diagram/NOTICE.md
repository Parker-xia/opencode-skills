# Attribution / Notice

`framework-diagram` includes and adapts work from **CVPR-Figure**:

- Source: https://github.com/ChizkiyahuOhayon/CVPR-Figure
- Author: Zhao Liu
- License: MIT (see `LICENSE` in this directory — Copyright (c) 2026 Zhao Liu)

Included from CVPR-Figure:

- the deterministic layout engine in `scripts/cvprfig/` and the CLI scripts
  `scripts/render.py`, `scripts/validate.py`, `scripts/audit_pptx.py`,
  `scripts/audit_pdf.py`, `scripts/export_pptx.py`, `scripts/from_code.py`,
  `scripts/make_stencil.py`;
- the paper-figure templates (`templates/teaser-comparison.yaml`,
  `pipeline-4stage.yaml`, `module-detail.yaml`, `attention-tokens.yaml`,
  `streaming-worldmodel.yaml`, `dual-branch.yaml`, `gated-module.yaml`,
  `framework-with-io.yaml`, `surroundview-pipeline.yaml`,
  `trainable-frozen.yaml`, `teacher-student.yaml`, `wrapped-pipeline.yaml`,
  `blindspot-teaser.yaml`, `study-overview.yaml`, `factorial-2x2.yaml`,
  `taxonomy.yaml`, `stencils`), the `static/core/` files and the
  paper-figure references (archetypes, house-style, spec-language,
  corpus-report, anti-ai-checklist, symbols-and-captions, after-handover,
  app-compatibility, case-studies, latex-integration, visio-workflow,
  from-code).

Added / merged for this repo:

- alignment workflow (duplicate check, requirement checklist, diagram-type
  classification, system composition vs internal function/data-flow view);
- visual review workflow and `scripts/check_diag.js`;
- layered product roadmap workflow, templates and scripts
  (`scripts/check_levels.py`, `scripts/render_roadmap.py`,
  `scripts/vertical_sheet.py`, `scripts/find_engine.py`,
  `templates/l0-context.yaml` ... `templates/phases.yaml`,
  `templates/product.yaml`, `templates/roadmap.yaml`, roadmap references);
- `templates/system-architecture.yaml`;
- English translation of the merged workflow documents.

Upstream project name: CVPR-Figure; skill directory renamed to
`framework-diagram` for the merged skill.
