# Sinbo Precision — CNC Costing Model

## The build-up

For a batch of $Q$ pieces:

$$\text{unit price} = \left( C_{mat} + C_{mach} + \frac{C_{setup}}{Q} + C_{finish} \right) \times (1 + m)$$

| Term | Formula | Notes |
|---|---|---|
| Material $C_{mat}$ | blank mass × price/kg (+ scrap %) | blank = part + allowance |
| Machining $C_{mach}$ | minutes ÷ 60 × machine rate | from removal volume / MRR |
| Setup $C_{setup}$ | setup hours × machine rate | amortised over the batch |
| Finishing $C_{finish}$ | per-part coating / anodize / plating | masking adds cost |
| Margin $m$ | shop margin % | overhead + profit |

Freight, packaging, inspection reports and tooling are typically quoted separately.

## Blank size

Add machining allowance around the part:

- XY: **+2.5 mm per side** (≈ 5 mm on L and W) so the face can be cleaned up.
- Z: **+1.5 mm per side** (≈ 3 mm on thickness).
- The blank can be cut from standard plate; if the next standard size is thicker,
  use it (less to pay for = cheaper).

$$\text{mass (kg)} = \frac{L \cdot W \cdot H \text{ (cm}^3\text{)} \times \rho}{1000}$$

Densities ρ (g/cm³): aluminium 2.70–2.81 · steel 7.85 · stainless 8.00 ·
brass 8.50 · copper 8.96 · titanium 4.43 · POM 1.41 · PC 1.20 · PA 1.14 · PEEK 1.32.

## Machining time quick estimate

$$\text{minutes} = \frac{\text{volume removed (mm}^3\text{)}}{\text{MRR (mm}^3/\text{min)}}$$

Conservative MRR defaults for roughing (shop-dependent, ask for the real number):

| Material | MRR (cm³/min) |
|---|---|
| Aluminium | 25 |
| Brass | 40 |
| Steel (mild/1045) | 12 |
| Stainless | 8 |
| Titanium | 4 |
| Engineering plastics | 30 |

Add time for finishing passes, drilling, tapping, deep pockets and 5-axis set-ups —
typically the removal-time estimate is **half** the real cycle time. For quoting at a
real shop use the CAM-estimated cycle time.

## Worked example

Part: 120 × 80 × 30 mm, 6061-T6, qty 10, 120 cm³ removed, 35 min cycle after layout,
rate $30/h, setup 1.5 h, bead blast $3/pc, margin 35 %.

| Line | Basis | $/pc |
|---|---|---:|
| Material | 125 × 85 × 33 mm blank = 0.35 dm³ × 2.70 g/cm³ = 0.95 kg × $4.5/kg | 4.27 |
| Machining | 35 min ÷ 60 × $30/h | 17.50 |
| Setup | 1.5 h × $30/h ÷ 10 | 4.50 |
| Finishing | bead blast | 3.00 |
| **Cost** | | **29.27** |
| **Price @35 %** | 29.27 × 1.35 | **39.52** |

At qty 1: material 4.27 + machining 17.50 + setup 45.00 + finish 3.00 = 69.77 →
$94.19. At qty 100: setup 0.45 → $35.64. **Setup amortisation is the big lever
between 1 and 10 pcs.**

## Default ranges for sanity-checking

| Parameter | Typical range |
|---|---|
| Machine rate (3-axis, CN) | $20–60 / h |
| Machine rate (5-axis) | $50–120 / h |
| Setup time (new part, 3-axis) | 0.5–2 h |
| Setup time (5-axis) | 1.5–4 h |
| Material allowance | 5–10 % scrap |
| Margin (job shop) | 15–40 % |
| Engineering / programming | $40–120 / h |

These are **illustrative guidelines**, not Sinbo's official price list. Always let the
shop confirm the final quote.

## Price-break behaviour

Setup is fixed per batch; material and machining are per piece:

$$\text{price}(Q) = \left(C_{per} + \frac{C_{setup}}{Q}\right)(1+m)$$

Doubling quantity reduces the setup share but does not halve per-piece price once
setup is amortised. Rule: ask for 1 / 10 / 100 / 1000 pcs breaks to see the knee.

## What adds time (and therefore cost)

- Tight tolerances: ±0.02 → slower feeds, more checks, higher scrap (see `cost-drivers.md`)
- Deep pockets / thin walls / small tools → reduced MRR
- 4/5-axis features, compound angles, undercuts
- Thin walls, tall features: fixturing or multiple setups
- Hard materials: titanium, stainless, hardened steel
- Surface finish: mirror polishing, applying masking
- Each additional setup / face adds setup + tolerance stack-up

> AI生成
