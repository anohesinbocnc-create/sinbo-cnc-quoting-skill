#!/usr/bin/env python3
"""
sinbo_cnc_quoting.py — transparent CNC quote worksheet calculators.

Sinbo Precision · https://sinbo-machining.com
MIT License · Python 3.8+, zero third-party dependencies.

The rates/prices are USER INPUTS — the defaults in the references are illustrative.
Usage examples:
    python sinbo_cnc_quoting.py blank  --l 120 --w 80 --h 30 --material al6061 --price-kg 4.5
    python sinbo_cnc_quoting.py time   --volume 120000 --material al6061
    python sinbo_cnc_quoting.py cost   --material-cost 1.8 --machining-min 35 --rate 30 \
                                       --setup-hours 1.5 --qty 10 --finish 3 --margin 35
    python sinbo_cnc_quoting.py breaks --material-cost 1.8 --machining-min 35 --rate 30 \
                                       --setup-hours 1.5 --finish 3 --margin 35 --qty 1,10,100,1000
    python sinbo_cnc_quoting.py checklist
    python sinbo_cnc_quoting.py list
"""
from __future__ import annotations

import argparse
import json
import sys

# --------------------------------------------------------------------------
# Data (illustrative defaults — user should override with shop/quoted values)
# --------------------------------------------------------------------------

# densities, g/cm³
DENSITY = {
    "al6061": 2.70, "al7075": 2.81, "al2024": 2.78, "al5083": 2.66,
    "steel": 7.85, "steel4140": 7.85, "ss304": 8.00, "ss316": 8.00,
    "brass": 8.50, "copper": 8.96, "ti64": 4.43,
    "pom": 1.41, "pc": 1.20, "pa": 1.14, "peek": 1.32, "abs": 1.04,
}

ALIASES = {
    "al6061": "al6061", "6061": "al6061", "al": "al6061", "aluminium": "al6061", "aluminum": "al6061",
    "al7075": "al7075", "7075": "al7075",
    "al2024": "al2024", "2024": "al2024",
    "al5083": "al5083", "5083": "al5083",
    "steel": "steel", "1018": "steel", "1045": "steel", "45#": "steel",
    "steel4140": "steel4140", "4140": "steel4140",
    "ss304": "ss304", "304": "ss304", "stainless": "ss304", "ss": "ss304",
    "ss316": "ss316", "316": "ss316",
    "brass": "brass", "c360": "brass", "copper": "copper", "cu": "copper",
    "ti64": "ti64", "ti": "ti64", "titanium": "ti64", "ti-6al-4v": "ti64",
    "pom": "pom", "delrin": "pom", "pc": "pc", "pa": "pa", "nylon": "pa",
    "peek": "peek", "abs": "abs",
}

# conservative roughing MRR defaults, cm³/min (illustrative only)
MRR = {
    "al6061": 25, "al7075": 25, "al2024": 25, "al5083": 25,
    "steel": 12, "steel4140": 10, "ss304": 8, "ss316": 8,
    "brass": 40, "copper": 30, "ti64": 4,
    "pom": 30, "pc": 30, "pa": 30, "peek": 20, "abs": 30,
}

CHECKLIST = [
    ("1", "3D STEP + 2D drawing PDF", "same revision?"),
    ("2", "Material + temper", "6061-T6 / 4140 pre-hard / 304 SS"),
    ("3", "Quantity + annual forecast", "for price breaks"),
    ("4", "Critical dimensions / tolerances", "the only ones that should be tight"),
    ("5", "Surface finish / coating + masking", "anodize, bead blast, plating"),
    ("6", "Heat treatment", "hardness, case depth"),
    ("7", "Inspection requirements", "FAI report, material cert"),
    ("8", "Packaging / delivery terms", "DAP / FOB, address"),
    ("9", "Target price / lead time", "helps the shop optimise"),
    ("10", "Setup / tooling charges", "one-time vs amortised"),
]


def _r(x, nd=2):
    return round(float(x), nd)


def _mat(m):
    key = (m or "al6061").strip().lower().replace(" ", "")
    if key not in ALIASES:
        raise SystemExit(f"unknown material '{m}' (known: {', '.join(sorted(set(ALIASES.values())))})")
    return ALIASES[key]


# --------------------------------------------------------------------------
# Calculations
# --------------------------------------------------------------------------

def blank(l, w, h, material="al6061", price_kg=None, allow_xy=2.5, allow_z=1.5):
    """Blank dimensions with machining allowance; mass and cost if price_kg given."""
    if l <= 0 or w <= 0 or h <= 0:
        raise SystemExit("l, w, h must be > 0")
    mat = _mat(material)
    bl = l + 2 * allow_xy
    bw = w + 2 * allow_xy
    bh = h + 2 * allow_z
    vol_cm3 = bl * bw * bh / 1000.0     # mm³ → cm³
    rho = DENSITY[mat]
    mass_g = vol_cm3 * rho
    mass_kg = mass_g / 1000.0
    out = {
        "material": mat,
        "part_lwh_mm": [_r(l, 1), _r(w, 1), _r(h, 1)],
        "allowance_xy_per_side_mm": allow_xy,
        "allowance_z_per_side_mm": allow_z,
        "blank_lwh_mm": [_r(bl, 1), _r(bw, 1), _r(bh, 1)],
        "volume_cm3": _r(vol_cm3, 2),
        "density_g_cm3": rho,
        "mass_kg": _r(mass_kg, 3),
    }
    if price_kg is not None:
        out["price_per_kg"] = _r(price_kg, 2)
        out["material_cost_per_part"] = _r(mass_kg * price_kg, 2)
    return out


def time_est(volume_mm3, material="al6061", mrr=None):
    """Roughing time estimate from removed volume (mm³) and MRR (cm³/min)."""
    if volume_mm3 <= 0:
        raise SystemExit("volume must be > 0")
    mat = _mat(material)
    rate = mrr if mrr is not None else MRR[mat]
    if rate <= 0:
        raise SystemExit("mrr must be > 0")
    minutes = (volume_mm3 / 1000.0) / rate
    return {
        "material": mat,
        "volume_mm3": _r(volume_mm3, 0),
        "mrr_cm3_per_min": _r(rate, 2),
        "roughing_minutes": _r(minutes, 1),
        "note": "roughing only — finishing/drilling/tapping add more; use CAM cycle time when available",
    }


def unit_cost(material_cost, machining_min, rate, setup_hours, qty,
              finish=0.0, margin=0.0):
    """Per-part cost build-up and price."""
    if qty <= 0:
        raise SystemExit("qty must be > 0")
    run_cost = machining_min / 60.0 * rate
    setup_cost = setup_hours * rate
    setup_per = setup_cost / qty
    cost = material_cost + run_cost + setup_per + finish
    price = cost * (1.0 + margin / 100.0)
    return {
        "qty": int(qty),
        "material_cost": _r(material_cost),
        "machining_min": _r(machining_min),
        "rate_per_h": _r(rate),
        "machining_cost": _r(run_cost),
        "setup_hours": _r(setup_hours, 2),
        "setup_cost_per_part": _r(setup_per),
        "finish_cost": _r(finish),
        "cost_per_part": _r(cost),
        "margin_pct": _r(margin, 1),
        "price_per_part": _r(price),
    }


def breaks(material_cost, machining_min, rate, setup_hours, finish, margin, qtys):
    rows = []
    for q in qtys:
        if q <= 0:
            continue
        rows.append(unit_cost(material_cost, machining_min, rate, setup_hours, q, finish, margin))
    return rows


# --------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------

def _emit(args, payload, text):
    if getattr(args, "json", False):
        print(json.dumps(payload, indent=2))
    else:
        print(text)


def main(argv=None):
    p = argparse.ArgumentParser(prog="sinbo_cnc_quoting.py",
                                description="Sinbo Precision — CNC quote worksheet calculators.")
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--json", action="store_true", help="print JSON")
    sub = p.add_subparsers(dest="cmd", required=True)

    def add(name, help_text):
        return sub.add_parser(name, help=help_text, parents=[common])

    s = add("blank", "blank size, mass, material cost")
    s.add_argument("--l", type=float, required=True)
    s.add_argument("--w", type=float, required=True)
    s.add_argument("--h", type=float, required=True)
    s.add_argument("--material", default="al6061")
    s.add_argument("--price-kg", type=float, default=None)
    s.add_argument("--allow-xy", type=float, default=2.5)
    s.add_argument("--allow-z", type=float, default=1.5)

    s = add("time", "roughing time from removed volume")
    s.add_argument("--volume", type=float, required=True, help="volume removed, mm³")
    s.add_argument("--material", default="al6061")
    s.add_argument("--mrr", type=float, default=None, help="override MRR in cm³/min")

    s = add("cost", "per-part cost build-up and price")
    s.add_argument("--material-cost", type=float, default=0.0)
    s.add_argument("--machining-min", type=float, required=True)
    s.add_argument("--rate", type=float, required=True, help="machine rate $/h")
    s.add_argument("--setup-hours", type=float, default=0.0)
    s.add_argument("--qty", type=float, required=True)
    s.add_argument("--finish", type=float, default=0.0)
    s.add_argument("--margin", type=float, default=0.0, help="margin % on cost")

    s = add("breaks", "price table for several quantities")
    s.add_argument("--material-cost", type=float, default=0.0)
    s.add_argument("--machining-min", type=float, required=True)
    s.add_argument("--rate", type=float, required=True)
    s.add_argument("--setup-hours", type=float, default=0.0)
    s.add_argument("--finish", type=float, default=0.0)
    s.add_argument("--margin", type=float, default=0.0)
    s.add_argument("--qty", required=True, help="comma list, e.g. 1,10,100,1000")

    add("checklist", "print the quote intake checklist")
    add("list", "dump the density / MRR tables as JSON")

    args = p.parse_args(argv)

    if args.cmd == "blank":
        r = blank(args.l, args.w, args.h, args.material, args.price_kg, args.allow_xy, args.allow_z)
        txt = (f"{r['material']} · part {r['part_lwh_mm'][0]:g}×{r['part_lwh_mm'][1]:g}×{r['part_lwh_mm'][2]:g} "
               f"→ blank {r['blank_lwh_mm'][0]:g}×{r['blank_lwh_mm'][1]:g}×{r['blank_lwh_mm'][2]:g} mm · "
               f"mass {r['mass_kg']:g} kg")
        if "material_cost_per_part" in r:
            txt += f" · material ${r['material_cost_per_part']:g}/pc"
        _emit(args, r, txt); return 0

    if args.cmd == "time":
        r = time_est(args.volume, args.material, args.mrr)
        _emit(args, r, f"{r['material']} · {r['volume_mm3']:g} mm³ ÷ {r['mrr_cm3_per_min']:g} cm³/min "
                       f"→ {r['roughing_minutes']:g} min roughing (finishing adds more)")
        return 0

    if args.cmd == "cost":
        r = unit_cost(args.material_cost, args.machining_min, args.rate, args.setup_hours,
                      args.qty, args.finish, args.margin)
        lines = [f"qty {r['qty']}: material {r['material_cost']:g} + machining {r['machining_cost']:g} "
                 f"+ setup/qty {r['setup_cost_per_part']:g} + finish {r['finish_cost']:g} "
                 f"= cost {r['cost_per_part']:g} → price {r['price_per_part']:g} (@{r['margin_pct']:g}%)"]
        _emit(args, r, "\n".join(lines)); return 0

    if args.cmd == "breaks":
        try:
            qtys = [int(float(x)) for x in args.qty.split(",") if x.strip()]
        except ValueError:
            raise SystemExit("--qty must be a comma list of integers, e.g. 1,10,100,1000")
        rows = breaks(args.material_cost, args.machining_min, args.rate, args.setup_hours,
                      args.finish, args.margin, qtys)
        lines = ["qty | cost/pc | price/pc"]
        for r in rows:
            lines.append(f"{r['qty']:>5} | {r['cost_per_part']:>8g} | {r['price_per_part']:>8g}")
        _emit(args, rows, "\n".join(lines)); return 0

    if args.cmd == "checklist":
        rows = [f"{i}. {a:<40} {b}" for i, (n, a, b) in enumerate(CHECKLIST, 1)]
        _emit(args, [{"n": n, "item": a, "note": b} for n, a, b in CHECKLIST],
              "Sinbo CNC quote intake checklist\n" + "\n".join(rows)); return 0

    if args.cmd == "list":
        print(json.dumps({"density_g_cm3": DENSITY, "mrr_cm3_per_min": MRR}, indent=2))
        return 0

    return 0


if __name__ == "__main__":
    sys.exit(main())