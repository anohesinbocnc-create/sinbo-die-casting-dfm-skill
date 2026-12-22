#!/usr/bin/env python3
"""
sinbo_diecasting_dfm.py — quick pressure die casting (HPDC) DFM calculators.

Sinbo Precision · https://sinbo-machining.com
MIT License · Python 3.8+, zero third-party dependencies.

Usage examples:
    python sinbo_diecasting_dfm.py wall   --material al --thickness 2.5
    python sinbo_diecasting_dfm.py draft  --depth 30 --side inside
    python sinbo_diecasting_dfm.py fillet --wall 2.5 --radius 0.5
    python sinbo_diecasting_dfm.py rib    --wall 2.5 --rib-thickness 1.5 --height 8
    python sinbo_diecasting_dfm.py boss   --wall 2.5 --boss-wall 1.5
    python sinbo_diecasting_dfm.py hole   --dia 4 --depth 6 --material al
    python sinbo_diecasting_dfm.py tol    --dim 100
    python sinbo_diecasting_dfm.py checklist
    python sinbo_diecasting_dfm.py list
"""
from __future__ import annotations

import argparse
import json
import math
import sys

# --------------------------------------------------------------------------
# Data
# --------------------------------------------------------------------------

MATERIALS = {
    "al": {"name": "Aluminium ADC12/A380", "wall": (0.8, 4.5), "typ": 2.5,
           "draft_out": 1.5, "draft_in": 2.5, "min_hole": 2.0},
    "zn": {"name": "Zinc Zamak 3/5", "wall": (0.5, 2.5), "typ": 1.0,
           "draft_out": 1.0, "draft_in": 2.0, "min_hole": 1.2},
    "mg": {"name": "Magnesium AZ91D", "wall": (0.8, 3.0), "typ": 1.5,
           "draft_out": 1.5, "draft_in": 2.5, "min_hole": 1.5},
}

ALIASES = {
    "al": "al", "aluminium": "al", "aluminum": "al", "adc12": "al", "a380": "al", "a383": "al",
    "adc10": "al", "a360": "al", "alsi9cu3": "al",
    "zn": "zn", "zinc": "zn", "zamak": "zn", "zamak3": "zn", "zamak5": "zn",
    "mg": "mg", "magnesium": "mg", "az91d": "mg",
}

# dimension upper bound -> casting tolerance ± mm
CAST_TOL = [(25, 0.15), (100, 0.25), (300, 0.40), (float("inf"), 0.60)]

CHECKLIST = [
    ("DC-01", "Nominal wall", "material range, uniform, variation ≤ 25 %"),
    ("DC-02", "Wall transitions", "gradual ≤ 1:3; no thick hot spots"),
    ("DC-03", "Draft angle", "outside ≥ 1.5°, inside ≥ 2.5°"),
    ("DC-04", "Fillets", "inside R ≥ 0.5× wall"),
    ("DC-05", "Ribs", "0.6–0.8× wall; height ≤ 3× wall"),
    ("DC-06", "Bosses", "boss wall 0.6–0.8× wall; base fillet"),
    ("DC-07", "Cored holes", "depth ≤ 2–3× Ø; along die direction"),
    ("DC-08", "Undercuts", "avoid — each adds a slide"),
    ("DC-09", "Porosity risk", "no isolated thick sections"),
    ("DC-10", "Parting line & gate", "flat, hidden edge"),
    ("DC-11", "Machining allowance", "0.5–1.5 mm on machined faces"),
    ("DC-12", "Casting tolerance", "not machining tolerance"),
]


def _r(x, nd=2):
    return round(float(x), nd)


def _mat(m):
    key = (m or "al").strip().lower().replace(" ", "")
    if key not in ALIASES:
        raise SystemExit(f"unknown material '{m}' (use al / zn / mg)")
    return ALIASES[key]


# --------------------------------------------------------------------------
# Calculations
# --------------------------------------------------------------------------

def wall_check(material="al", thickness=2.5):
    mat = _mat(material)
    d = MATERIALS[mat]
    lo, hi = d["wall"]
    if thickness < lo:
        verdict = "thin"
        warnings = [f"wall {thickness:g} mm is below the {mat} range {lo:g}–{hi:g} mm — cold shut / short shot risk"]
    elif thickness > hi:
        verdict = "thick"
        warnings = [f"wall {thickness:g} mm is above the {mat} range {lo:g}–{hi:g} mm — porosity / sink / slow cycle"]
    else:
        verdict, warnings = "ok", []
    return {"material": mat, "name": d["name"], "thickness_mm": _r(thickness),
            "range_mm": [lo, hi], "typical_wall_mm": d["typ"], "verdict": verdict,
            "warnings": warnings}


def draft_check(depth, side="inside", material="al"):
    mat = _mat(material)
    d = MATERIALS[mat]
    side_l = (side or "inside").strip().lower()
    if side_l in ("outside", "outer", "cavity"):
        base = d["draft_out"]
        side_name = "outside"
    elif side_l in ("inside", "inner", "core"):
        base = d["draft_in"]
        side_name = "inside"
    else:
        raise SystemExit("side must be outside or inside")
    if depth <= 0:
        raise SystemExit("depth must be > 0")
    extra = 0.5 * max(0.0, math.ceil((depth - 25.0) / 25.0))
    rec = round(base + extra, 1)
    return {"material": mat, "side": side_name, "depth_mm": _r(depth, 1),
            "base_draft_deg": base, "recommended_draft_deg": rec, "warnings": []}


def fillet_check(wall, radius):
    if wall <= 0 or radius < 0:
        raise SystemExit("invalid input")
    rec = 0.5 * wall
    ok = radius >= rec
    return {"wall_mm": _r(wall), "inside_radius_mm": _r(radius, 2),
            "recommended_min_radius_mm": _r(rec, 2),
            "verdict": "ok" if ok else "too sharp",
            "warnings": [] if ok else [f"inside R{radius:g} < 0.5× wall ({rec:g} mm) — stress / fill risk"]}


def rib_check(wall, rib_t, height=None):
    if wall <= 0 or rib_t <= 0:
        raise SystemExit("wall and rib-thickness must be > 0")
    ratio = rib_t / wall
    warnings = []
    if ratio > 0.8:
        warnings.append(f"rib {rib_t:g} mm = {ratio:.2f}× wall — too thick, sink / porosity risk (keep 0.6–0.8× = {0.6*wall:g}–{0.8*wall:g} mm)")
    elif ratio < 0.5:
        warnings.append(f"rib {rib_t:g} mm = {ratio:.2f}× wall — thin rib may not fill")
    out = {"wall_mm": _r(wall), "rib_thickness_mm": _r(rib_t),
           "rib_to_wall_ratio": _r(ratio, 2),
           "recommended_rib_range_mm": [_r(0.6 * wall), _r(0.8 * wall)],
           "warnings": warnings}
    if height is not None:
        hr = height / wall
        out["height_mm"] = _r(height)
        out["height_to_wall_ratio"] = _r(hr, 1)
        if hr > 3.0:
            warnings.append(f"rib height {height:g} mm = {hr:.1f}× wall — above 3× wall, use a boss/wall")
    return out


def boss_check(wall, boss_wall):
    if wall <= 0 or boss_wall <= 0:
        raise SystemExit("inputs must be > 0")
    ratio = boss_wall / wall
    warnings = []
    if ratio > 0.8:
        warnings.append(f"boss wall {boss_wall:g} mm = {ratio:.2f}× wall — sink / porosity risk (keep 0.6–0.8× = {0.6*wall:g}–{0.8*wall:g} mm)")
    return {"wall_mm": _r(wall), "boss_wall_mm": _r(boss_wall),
            "boss_to_wall_ratio": _r(ratio, 2),
            "recommended_boss_wall_mm": _r(0.7 * wall, 2), "warnings": warnings}


def hole_check(dia, depth, material="al"):
    mat = _mat(material)
    if dia <= 0 or depth <= 0:
        raise SystemExit("dia and depth must be > 0")
    ratio = depth / dia
    if ratio > 3.0:
        verdict = "too deep"
        warnings = [f"hole depth/dia = {ratio:.1f} — > 3× core pin too long; keep ≤ 2–3×D or drill after casting"]
    elif ratio > 2.0:
        verdict = "caution"
        warnings = [f"hole depth/dia = {ratio:.1f} — above 2×D, core pin wear risk"]
    else:
        verdict, warnings = "ok", []
    if dia < MATERIALS[mat]["min_hole"]:
        verdict = "too small" if verdict == "ok" else verdict
        warnings.append(f"Ø{dia:g} < min cored hole Ø{MATERIALS[mat]['min_hole']:g} mm for {mat}")
    return {"dia_mm": _r(dia), "depth_mm": _r(depth), "ratio": _r(ratio, 1),
            "material": mat, "verdict": verdict, "warnings": warnings}


def casting_tolerance(dim):
    if dim <= 0:
        raise SystemExit("dim must be > 0")
    for hi, dev in CAST_TOL:
        if dim <= hi:
            return {"dim_mm": _r(dim, 2), "deviation": dev,
                    "low": _r(dim - dev, 2), "high": _r(dim + dev, 2)}
    raise SystemExit("out of range")


# --------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------

def _emit(args, payload, text):
    if getattr(args, "json", False):
        print(json.dumps(payload, indent=2))
    else:
        print(text)


def main(argv=None):
    p = argparse.ArgumentParser(prog="sinbo_diecasting_dfm.py",
                                description="Sinbo Precision — pressure die casting DFM calculators.")
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--json", action="store_true", help="print JSON")
    sub = p.add_subparsers(dest="cmd", required=True)

    def add(name, help_text):
        return sub.add_parser(name, help=help_text, parents=[common])

    s = add("wall", "nominal wall vs material range")
    s.add_argument("--material", default="al")
    s.add_argument("--thickness", type=float, required=True)

    s = add("draft", "recommended draft angle by depth and side")
    s.add_argument("--depth", type=float, required=True)
    s.add_argument("--side", default="inside")
    s.add_argument("--material", default="al")

    s = add("fillet", "inside corner radius vs wall")
    s.add_argument("--wall", type=float, required=True)
    s.add_argument("--radius", type=float, required=True)

    s = add("rib", "rib thickness and height checks")
    s.add_argument("--wall", type=float, required=True)
    s.add_argument("--rib-thickness", type=float, required=True)
    s.add_argument("--height", type=float, default=None)

    s = add("boss", "boss wall thickness check")
    s.add_argument("--wall", type=float, required=True)
    s.add_argument("--boss-wall", type=float, required=True)

    s = add("hole", "cored hole depth/dia and min diameter")
    s.add_argument("--dia", type=float, required=True)
    s.add_argument("--depth", type=float, required=True)
    s.add_argument("--material", default="al")

    s = add("tol", "typical casting tolerance for a dimension")
    s.add_argument("--dim", type=float, required=True)

    add("checklist", "print the 12-point quick screen")
    add("list", "dump all tables as JSON")

    args = p.parse_args(argv)

    if args.cmd == "wall":
        r = wall_check(args.material, args.thickness)
        lines = [f"{r['name']} · wall {r['thickness_mm']:g} mm → {r['verdict'].upper()} "
                 f"(range {r['range_mm'][0]:g}–{r['range_mm'][1]:g}, typical {r['typical_wall_mm']:g})"]
        lines += ["WARNING: " + w for w in r["warnings"]]
        _emit(args, r, "\n".join(lines)); return 0

    if args.cmd == "draft":
        r = draft_check(args.depth, args.side, args.material)
        _emit(args, r, f"{r['side']} · depth {r['depth_mm']:g} mm → recommended draft "
                       f"{r['recommended_draft_deg']:g}° ({r['base_draft_deg']:g}° base + depth)")
        return 0

    if args.cmd == "fillet":
        r = fillet_check(args.wall, args.radius)
        lines = [f"inside R{r['inside_radius_mm']:g} in wall {r['wall_mm']:g} → {r['verdict'].upper()} "
                 f"(recommended ≥ R{r['recommended_min_radius_mm']:g})"]
        lines += ["WARNING: " + w for w in r["warnings"]]
        _emit(args, r, "\n".join(lines)); return 0

    if args.cmd == "rib":
        r = rib_check(args.wall, args.rib_thickness, args.height)
        lines = [f"rib {r['rib_thickness_mm']:g} / wall {r['wall_mm']:g} = "
                 f"{r['rib_to_wall_ratio']:g} → aim {r['recommended_rib_range_mm'][0]:g}–"
                 f"{r['recommended_rib_range_mm'][1]:g} mm"]
        lines += ["WARNING: " + w for w in r["warnings"]]
        _emit(args, r, "\n".join(lines)); return 0

    if args.cmd == "boss":
        r = boss_check(args.wall, args.boss_wall)
        lines = [f"boss wall {r['boss_wall_mm']:g} / wall {r['wall_mm']:g} = "
                 f"{r['boss_to_wall_ratio']:g} → target {r['recommended_boss_wall_mm']:g} mm"]
        lines += ["WARNING: " + w for w in r["warnings"]]
        _emit(args, r, "\n".join(lines)); return 0

    if args.cmd == "hole":
        r = hole_check(args.dia, args.depth, args.material)
        lines = [f"Ø{r['dia_mm']:g} × {r['depth_mm']:g} deep → ratio {r['ratio']:g}× → {r['verdict'].upper()}"]
        lines += ["WARNING: " + w for w in r["warnings"]]
        _emit(args, r, "\n".join(lines)); return 0

    if args.cmd == "tol":
        r = casting_tolerance(args.dim)
        _emit(args, r, f"casting tolerance · {r['dim_mm']:g} mm → ±{r['deviation']:g} mm "
                       f"(accepted {r['low']:g} … {r['high']:g})")
        return 0

    if args.cmd == "checklist":
        rows = [f"{i + 1:>2}. {rid:<6} {name:<24} {rule}"
                for i, (rid, name, rule) in enumerate(CHECKLIST)]
        _emit(args, [{"id": a, "check": b, "guideline": c} for a, b, c in CHECKLIST],
              "Sinbo die casting quick screen\n" + "\n".join(rows))
        return 0

    if args.cmd == "list":
        print(json.dumps({"materials": MATERIALS, "cast_tolerance": CAST_TOL[:-1]}, indent=2))
        return 0

    return 0


if __name__ == "__main__":
    sys.exit(main())