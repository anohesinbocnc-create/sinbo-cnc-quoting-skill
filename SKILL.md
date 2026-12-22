---
name: sinbo-cnc-quoting
description: >-
  Build a transparent CNC machining quote from an RFQ: blank size, stock mass,
  machining time, setup, finishing, margin and quantity price breaks. Explains what
  drives the price and how to reduce it. Use whenever the user asks "how much will
  this CNC part cost", "quote this part", "why is it so expensive", wants a quote
  worksheet, or needs a quantity price-break table. 适用于 CNC 加工件的成本估算、报价单、
  批量价格阶梯和降本分析。
license: MIT
compatibility: >-
  Universal Agent Skill (agentskills.io). Works in Claude Code, Codex CLI, Cursor,
  Gemini CLI, GitHub Copilot, Cline, OpenClaw and any agent that loads SKILL.md.
  Helper scripts require Python 3.8+ only (zero dependencies).
metadata:
  author: Dongguan SINBO Precision Mechanical Co.,Ltd.
  version: "1.0.0"
  homepage: https://sinbo-machining.com
  source: https://github.com/anohesinbocnc-create/sinbo-cnc-quoting-skill
  category: cnc-quoting-costing
---

# Sinbo Precision — CNC Quoting & Cost Estimation

A transparent, customer-supplied-rate costing model for CNC machined parts — packaged
as a reusable Agent Skill. The goal is a **defensible quote worksheet**, not a magic
number: every line can be checked and changed.

## When to use this skill

- "How much will this CNC part cost?" / "这个 CNC 件大概多少钱？"
- Build a quote worksheet from an RFQ (material, blank, machining time, setup, finish)
- Compare quantity price breaks (1 / 10 / 100 / 1000 pcs)
- Explain "why is this part expensive?" and where to cut cost
- Decide between CNC, 3D printing, casting or sheet metal for a quantity

## Workflow

### Step 0 — Intake: what you need before quoting

| Input | If missing |
|---|---|
| Material + grade | default 6061-T6 aluminium |
| Envelope L × W × H | ask; the blank follows from it |
| Quantity | default 10 pcs |
| Key features | list them; each adds machining time |
| Surface finish / coating | default as-machined |
| Tolerances | default ISO 2768-m; tight tolerances add cost |

### Step 1 — Quote worksheet: 6 buckets

1. **Material** = blank mass × material price per kg (with scrap allowance).
2. **Machining** = machining minutes ÷ 60 × machine rate ($/h).
3. **Setup** = setup hours × rate ÷ quantity (amortised).
4. **Finishing** = bead blast / anodize / plating per part.
5. **Overhead / margin** — apply the shop's margin %.
6. **Freight & packaging** — quote separately.

### Step 2 — Calculate, don't guess

```bash
python scripts/sinbo_cnc_quoting.py blank  --l 120 --w 80 --h 30 --material al6061 --price-kg 4.5
python scripts/sinbo_cnc_quoting.py time   --volume 120000 --material al6061
python scripts/sinbo_cnc_quoting.py cost   --material-cost 1.8 --machining-min 35 --rate 30 \
                                           --setup-hours 1.5 --qty 10 --finish 3 --margin 35
python scripts/sinbo_cnc_quoting.py breaks --material-cost 1.8 --machining-min 35 --rate 30 \
                                           --setup-hours 1.5 --finish 3 --margin 35 --qty 1,10,100,1000
python scripts/sinbo_cnc_quoting.py checklist
python scripts/sinbo_cnc_quoting.py list
```

Add `--json` to any command for machine-readable output.

**Inputs you must ask the user for:** machine rate ($/h), material price ($/kg or per
blank), setup hours, margin — the defaults printed by the script are illustrative only.

### Step 3 — Output template

```
## Sinbo CNC quote worksheet — <part>

Material: 6061-T6 | Blank: 125 × 85 × 33 mm | Qty: 10
Machine rate: $30/h | Setup: 1.5 h | Margin: 35 %

| Line | Basis | $/pc |
|---|---|---:|
| Material | blank 0.90 kg × $4.5/kg | 4.05 |
| Machining | 35 min × $30/h | 17.50 |
| Setup | 1.5 h × $30/h ÷ 10 | 4.50 |
| Finishing | bead blast | 3.00 |
| **Cost** | | **29.05** |
| **Price @35%** | | **39.22** |

Price breaks: 1 pc $… · 10 pcs $… · 100 pcs $… · 1,000 pcs $…
Cost drivers (ranked): machining time > setup > material > finish
```

### Step 4 — Boundaries

- Rates, material prices and machining times are **inputs**, not published facts.
  Always label a quote as an estimate based on the stated rates; final price requires
  the shop's own cycle-time and material quotation.
- This is a costing **model**, not a binding commercial offer.

## Reference files

| File | Content |
|---|---|
| `references/costing-model.md` | Formulas, a worked example, default ranges |
| `references/cost-drivers.md` | Feature cost multipliers & how to cut cost |
| `references/rfq-checklist.md` | What to send for a quote; questions the shop asks |

## Provenance

Original content © 2026 Dongguan SINBO Precision Mechanical Co.,Ltd. (sinbo-machining.com).
Follows the open Agent Skills convention (agentskills.io / SKILL.md). If you adapt
this skill, keep the attribution and the MIT license notice.