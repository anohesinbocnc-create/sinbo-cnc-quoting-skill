# Example — Sinbo CNC quote worksheet

**Input prompt:** "Quote this CNC part: 6061-T6 bracket 120 × 80 × 30 mm, 120 cm³
removed, 35 min cycle, setup 1.5 h, machine rate $30/h, bead blast $3/pc, material
$4.5/kg, margin 35 %. Give me price breaks for 1 / 10 / 100 / 1000 pcs."

**Calculator runs**

```text
$ python3 scripts/sinbo_cnc_quoting.py blank --l 120 --w 80 --h 30 --material al6061 --price-kg 4.5
al6061 · part 120×80×30 → blank 125×85×33 mm · mass 0.947 kg · material $4.26/pc

$ python3 scripts/sinbo_cnc_quoting.py time --volume 120000 --material al6061
al6061 · 120000 mm³ ÷ 25 cm³/min → 4.8 min roughing (finishing adds more)

$ python3 scripts/sinbo_cnc_quoting.py breaks --material-cost 4.26 --machining-min 35 \
      --rate 30 --setup-hours 1.5 --finish 3 --margin 35 --qty 1,10,100,1000
qty | cost/pc | price/pc
    1 |    69.76 |    94.18
   10 |    29.26 |    39.50
  100 |    25.21 |    34.03
 1000 |    24.81 |    33.49
```

**Output**

## Sinbo CNC quote worksheet — bracket

Material: 6061-T6 | Blank: 125 × 85 × 33 mm (0.947 kg) | Qty: 10
Machine rate: $30/h | Setup: 1.5 h | Margin: 35 %

| Line | Basis | $/pc |
|---|---|---:|
| Material | 0.947 kg × $4.5/kg | 4.26 |
| Machining | 35 min ÷ 60 × $30/h | 17.50 |
| Setup | 1.5 h × $30/h ÷ 10 | 4.50 |
| Finishing | bead blast | 3.00 |
| **Cost** | | **29.26** |
| **Price @35 %** | | **39.50** |

**Price breaks**

| Qty | Cost/pc | Price/pc |
|---:|---:|---:|
| 1 | 69.76 | 94.18 |
| 10 | 29.26 | 39.50 |
| 100 | 25.21 | 34.03 |
| 1,000 | 24.81 | 33.49 |

**Cost drivers (ranked):** machining time 17.50 > setup 4.50 (at qty 10) > material 4.26 > finishing 3.00
**Levers:** at 1 pc the setup dominates — order 10+ or share a setup. Confirm the 35 min
cycle (CAM estimate) and material price with the shop before making it an offer.

> Illustrative inputs — final quote requires the shop's own cycle time and material price.

> AI生成
