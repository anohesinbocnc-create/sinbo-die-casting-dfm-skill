# Example — Sinbo die casting DFM review

**Input prompt:** "Review this die cast housing: ADC12 aluminium, nominal wall 2.5 mm,
rib 2.4 mm × 8 mm high, 30 mm deep inside wall with 0° draft, inside corner R0.5,
Ø4 × 12 mm cored hole, 100 mm overall length, 5,000 pcs."

**Calculator runs**

```text
$ python3 scripts/sinbo_diecasting_dfm.py wall --material al --thickness 2.5
Aluminium ADC12/A380 · wall 2.5 mm → OK (range 0.8–4.5, typical 2.5)

$ python3 scripts/sinbo_diecasting_dfm.py rib --wall 2.5 --rib-thickness 2.4 --height 8
rib 2.4 / wall 2.5 = 0.96 → aim 1.5–2 mm
WARNING: rib 2.4 mm = 0.96× wall — too thick, sink / porosity risk (keep 0.6–0.8× = 1.5–2 mm)
WARNING: rib height 8 mm = 3.2× wall — above 3× wall, use a boss/wall

$ python3 scripts/sinbo_diecasting_dfm.py draft --depth 30 --side inside
inside · depth 30 mm → recommended draft 3° (2.5° base + depth)

$ python3 scripts/sinbo_diecasting_dfm.py fillet --wall 2.5 --radius 0.5
inside R0.5 in wall 2.5 → TOO SHARP (recommended ≥ R1.25)

$ python3 scripts/sinbo_diecasting_dfm.py hole --dia 4 --depth 12
Ø4 × 12 deep → ratio 3× → CAUTION

$ python3 scripts/sinbo_diecasting_dfm.py tol --dim 100
casting tolerance · 100 mm → ±0.25 mm (accepted 99.75 … 100.25)
```

**Output**

## Sinbo die casting DFM review — housing

Material: ADC12 | Qty: 5,000 | Process: HPDC | Die: 2-plate steel
Verdict: **FIX BEFORE TOOLING**

| # | Severity | Rule | Finding | Fix |
|---|----------|------|---------|-----|
| 1 | BLOCKER | DC-03 | 30 mm deep inside wall has 0° draft (needs ≥ 3°) | Add ≥ 3° inside draft per side |
| 2 | WARNING | DC-05 | Rib 2.4 mm on 2.5 mm wall (0.96×) → sink / porosity; height 3.2× wall | Rib ≤ 2.0 mm (0.8× wall); height ≤ 7.5 mm or make a boss |
| 3 | WARNING | DC-04 | Inside corner R0.5 < 0.5× wall = 1.25 mm | Change to R1.25–R1.5 |
| 4 | WARNING | DC-07 | Ø4 × 12 mm cored hole (3×D) → core pin wear risk | Keep ≤ 8 mm deep or drill after casting |
| 5 | NOTE | DC-12 | 100 mm cast dimension → ±0.25 mm typical | If tighter is needed, machine the faces |
| 6 | NOTE | DC-11 | No machining allowance stated | Add 1.0 mm to machined faces |
| 7 | NOTE | DC-09 | Check for isolated thick sections around the rib base | Run a fill / solidification simulation |

**Cost hints:** fixing the rib and draft avoids a visible sink and a stuck part during
first shots. Confirm the tolerance intent (as-cast vs machined) before cutting steel.

> General shop defaults — confirm with the die caster and a fill/solidification simulation.

> AI生成
