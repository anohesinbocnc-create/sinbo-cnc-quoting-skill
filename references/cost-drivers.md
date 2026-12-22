# Sinbo Precision — CNC Cost Drivers & Levers

## What really drives the price (ranked)

1. **Machining time** — volume removed, toolpath length, number of operations.
2. **Setups / fixturing** — every extra face and orientation costs.
3. **Material** — alloy/grade and how much is cut away; buy-to-size helps.
4. **Tolerance** — every tight tolerance can add 20–50 %.
5. **Surface finish & coating** — polishing, masking, coating.
6. **Quantity** — setup amortisation; 1 pc vs 100 pcs changes per-piece a lot.
7. **Inspection / documentation** — FAI reports, CMM programs.

## Typical cost levers (qualitative, not a price list)

| Feature / choice | Cost impact |
|---|---|
| ±0.05 → ±0.02 mm tolerance | high (slower feeds, gauging, scrap) |
| 3-axis → 5-axis | high (rate + setup) |
| Simple → complex geometry | high (cycle time) |
| Standard alloy → titanium / superalloy | high (material + slow cutting) |
| Add anodize / plating | medium |
| Mirror polish / cosmetic | medium |
| Deep pocket (L/D > 4) | medium–high |
| Thin wall (< 1.5 mm, tall) | medium–high |
| Many holes/taps | adds time (each hole ~ minutes) |
| Extra setup / face | medium (adds setup + stack-up) |
| Quantity 1 → 10 | big drop per piece (setup share) |
| Prototype (no fixture) → production (dedicated fixture) | amortised over volume |

## How to cut cost (talk to the designer)

1. **Loosen over-tight tolerances** — use ISO 2768-m except where mating.
2. **Increase internal corner radii** — default R3 instead of R0.5.
3. **Reduce pocket depth**; open one side of deep pockets.
4. **Use standard stock** thickness (5, 6, 8, 10, 12, 15, 16, 20, 25, 30 mm).
5. **Fewer setups** — design all features on 1–2 faces.
6. **Use standard fastener sizes** and fewer threaded holes.
7. **Replace exotic alloy** with 6061 / 304 / 4140 where function allows.
8. **Drop unnecessary finish** or use a cheaper one (as-machined vs polished).
9. **Order more** or share a setup with similar parts.
10. **Consider a different process** — sheet metal, stamping, casting or 3D printing
    may be cheaper at the required volume.

## Quantity choice guide (rough)

| Qty | Likely best process |
|---|---|
| 1–10 | CNC machining (no tooling) |
| 10–100 | CNC machining; maybe vacuum casting if many complex parts |
| 100–1,000 | CNC with fixture; sheet metal for thin parts; soft tooling for plastic |
| 1,000–10,000 | Stamping, die casting, injection molding — tooling pays back |
| 10,000+ | Stamping / die casting / injection molding / MIM |

Always compare the **tooling + unit price × qty** total, not only unit price.

## Cost red flags to mention in a quote review

- "±0.01 on all dimensions" → usually a beginner's callout, recalc with ISO 2768-m.
- Mirror finish on hidden faces → delete or change to as-machined.
- Tolerances on non-functional faces → delete.
- Deep narrow pockets or sharp inside corners → redesign.
- Unsupported thin walls → add ribs or thicken.
- Unclear finish/masking → confirm before quoting (may change price 10–20 %).

> AI生成
