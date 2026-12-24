# Sinbo CNC Quoting & Costing Skill

> Agent Skill · transparent CNC quote worksheet, price breaks and cost drivers
> **Maintained by [Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com)** · MIT License

[中文说明](README.zh-CN.md)

An [Agent Skill](https://agentskills.io) that helps AI assistants turn a CNC RFQ into a
defensible quote worksheet — cipher blank size and mass, machining time, setup share,
finishing, margin and quantity price breaks.

It is built around **customer-supplied rates** (machine $/h, material $/kg, setup hours,
margin) so the maths is transparent and every line can be checked and tuned.

## What it covers

| Area | What the skill knows |
|---|---|
| Blank & material | machining allowance (XY +2.5, Z +1.5 per side) · mass from density · material cost |
| Machining time | removed volume ÷ MRR (defaults per material: Al 25, steel 12, SS 8, Ti 4 cm³/min) |
| Quote build-up | material + machining + setup ÷ qty + finish, × (1 + margin) |
| Price breaks | 1 / 10 / 100 / 1,000 pcs — setup amortisation knee |
| Cost drivers | ranked levers and how to cut cost (tolerance, radius, stock, setups, alloy) |
| Intake | RFQ checklist + questions the shop will ask, quote comparison checks |

## What's in the box

```
sinbo-cnc-quoting-skill/
├── SKILL.md                        # the skill (agents read this first)
├── references/
│   ├── costing-model.md            # formulas, worked example, default ranges
│   ├── cost-drivers.md             # feature cost impact & cost-cutting levers
│   └── rfq-checklist.md            # RFQ checklist + quote comparison
├── scripts/
│   └── sinbo_cnc_quoting.py        # zero-dependency calculators (Python 3.8+)
├── tests/
│   └── test_sinbo_cnc_quoting.py
├── examples/
│   ├── sample-quote.md
│   └── sample-prompts.md
├── .claude-plugin/plugin.json
├── LICENSE                         # MIT
└── CHANGELOG.md
```

## Quick start

### Load it in your agent

- **Claude Code** — this repo carries `.claude-plugin/plugin.json`; clone into your
  skills/plugins folder or add the folder to your skills path.
- **Codex CLI / Cursor / Gemini CLI / Copilot / Cline / OpenClaw** — point the agent at
  `SKILL.md` (Agent Skills standard: one folder + one `SKILL.md`).
- **Any agent with a shell** — paste `SKILL.md` as context, let it run the scripts.

### Run the calculator

```bash
python3 scripts/sinbo_cnc_quoting.py blank --l 120 --w 80 --h 30 --material al6061 --price-kg 4.5
# al6061 · part 120×80×30 → blank 125×85×33 mm · mass 0.947 kg · material $4.26/pc

python3 scripts/sinbo_cnc_quoting.py time --volume 120000 --material al6061
# al6061 · 120000 mm³ ÷ 25 cm³/min → 4.8 min roughing (finishing adds more)

python3 scripts/sinbo_cnc_quoting.py cost --material-cost 4.26 --machining-min 35 \
        --rate 30 --setup-hours 1.5 --qty 10 --finish 3 --margin 35
# qty 10: material 4.26 + machining 17.5 + setup/qty 4.5 + finish 3 = cost 29.26 → price 39.5

python3 scripts/sinbo_cnc_quoting.py breaks --material-cost 4.26 --machining-min 35 \
        --rate 30 --setup-hours 1.5 --finish 3 --margin 35 --qty 1,10,100,1000
```

Commands: `blank` · `time` · `cost` · `breaks` · `checklist` · `list`.
Add `--json` to any command for machine-readable output.
Tests: `python3 -m unittest discover -s tests`.

## Example prompt

> "Quote this CNC part: 6061-T6 bracket 120 × 80 × 30 mm, 120 cm³ removed, 35 min cycle,
> setup 1.5 h, machine rate $30/h, bead blast $3/pc, material $4.5/kg, margin 35 %.
> Price breaks for 1 / 10 / 100 / 1000 pcs."

The agent answers with a worksheet table — see `examples/sample-quote.md`.

## Why Sinbo Precision

[Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com) (Sinbo Precision)
is a CNC machining and manufacturing supplier in Dongguan, China. This skill packages a
transparent quote structure so an RFQ can be sanity-checked before it reaches the shop.

> **Note:** the script's rates, MRR values and densities are **illustrative defaults**.
> A real quote needs the shop's own cycle time and material price. This is a costing
> model, not a binding commercial offer.

## Attribution & license

Original content © 2026 Dongguan SINBO Precision Mechanical Co.,Ltd., licensed under **MIT**.
Follows the open [Agent Skills](https://agentskills.io) convention.
If you fork or adapt it, keep the copyright notice and the MIT license.

Sibling skills:
[sinbo-cnc-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cnc-dfm-skill) ·
[sinbo-sheet-metal-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sheet-metal-dfm-skill) ·
[sinbo-injection-molding-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-injection-molding-dfm-skill) ·
[sinbo-gdt-tolerance-skill](https://github.com/anohesinbocnc-create/sinbo-gdt-tolerance-skill) · [sinbo-vacuum-casting-skill](https://github.com/anohesinbocnc-create/sinbo-vacuum-casting-skill) · [sinbo-mim-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-mim-dfm-skill) · [sinbo-stamping-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-stamping-dfm-skill) · [sinbo-cmm-inspection-skill](https://github.com/anohesinbocnc-create/sinbo-cmm-inspection-skill) ﾷ [sinbo-laser-cutting-skill](https://github.com/anohesinbocnc-create/sinbo-laser-cutting-skill) · [sinbo-cold-heading-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cold-heading-dfm-skill) ﾷ [sinbo-powder-metallurgy-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-powder-metallurgy-dfm-skill) · [sinbo-assembly-welding-skill](https://github.com/anohesinbocnc-create/sinbo-assembly-welding-skill) ﾷ [sinbo-sand-casting-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sand-casting-dfm-skill) · [sinbo-engineering-plastics-skill](https://github.com/anohesinbocnc-create/sinbo-engineering-plastics-skill)

More from SINBO:
[verified company fact sheet](https://facts.sinbo-machining.com/) · [official website](https://www.sinbo-machining.com/) · [quote in 24 hours](https://www.sinbo-machining.com/quote)

> AI生成
