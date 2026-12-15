# DocPilot — a worked roadmap

A complete, runnable example of the 4+1 level model. DocPilot is a fictional AI
workspace that answers from a team's own documents with citations. The product
is unimportant; the **shape of the chain** is what to copy.

## What to look at

1. `roadmap.yaml` — five levels, each with one claim, one root, and explicit
   parent links. This is the argument.
2. **L0** — the value chain: users → surfaces → capabilities → platform. The
   Answer Engine is the only bold box; its caption points to L1.
3. **L1** — three services, one state layer, one LLM dependency. Query & Answer
   is bold and points to L2.
4. **L2** — the answer pipeline. Retrieve is bold and points to L3; the
   guardrails column carries a named fallback (`on low confidence`).
5. **L3** — the contested decision: two retrieval paths fused by rank. The
   right column carries the numbers (p95, index lag) and the fallback.
6. **P** — phases as risk retirement, with an explicit `Not now` column.

The same orange means "our capability" at every level. The same grey means
"actor". That is enforced by `product.yaml`, not by hand.

## Reproduce

```powershell
$SKILL = "D:\opencode\config\opencode\skills\product-tech-roadmap"
python "$SKILL\scripts\check_levels.py" ".\roadmap.yaml" --index ".\out\index.md"
python "$SKILL\scripts\render_roadmap.py" ".\roadmap.yaml" --out ".\out"
```

Open `out/index.md` for the claim table and links to SVG/PDF/PNG/PPTX.

## Reuse

Do not edit this folder to start a new product. Copy `../../templates/` into a
new project directory, fill `product.yaml`, write `roadmap.yaml`, then adapt the
five specs. This example exists to show what "done" looks like.
