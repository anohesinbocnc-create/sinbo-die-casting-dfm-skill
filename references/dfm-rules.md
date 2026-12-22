# Sinbo Precision — Pressure Die Casting DFM Rule Book

Rule IDs `DC-01` … `DC-18`. Shop defaults for high-pressure die casting (HPDC) of
aluminium (ADC12/A380), zinc (Zamak) and magnesium (AZ91D). Confirm critical cases
with the die caster and a fill/solidification simulation.

**Severity scale:** `BLOCKER` = cannot fill / release / cast as drawn ·
`WARNING` = castable but porosity, sink, warp or slider cost · `NOTE` = suggestion.

---

## Wall and features

### DC-01 — Nominal wall thickness

| Alloy | Typical wall (mm) | Range (mm) |
|---|---|---|
| Aluminium ADC12 / A383 | 2.5 | 0.8–4.5 |
| Aluminium A380 / ADC10 | 2.5 | 0.8–4.5 |
| Zinc Zamak 3 / 5 | 1.0 | 0.5–2.5 |
| Magnesium AZ91D | 1.5 | 0.8–3.0 |

- Keep wall thickness as **uniform** as possible — thick-to-thin differences cause
  porosity, sink and distortion.
- Wall variation across the part ≤ **25 %**.
- Thin walls fill fast and freeze quickly → good; but too thin (below range) gives
  cold shuts and short shots.

### DC-02 — Wall transitions

- Thick-to-thin transition slope ≤ **1 : 3**; add radii at the step.
- Avoid isolated heavy masses (boss cores, thick lugs) — they are hot spots that
  freeze last and create **porosity / shrinkage cavities** (see DC-09).
- **Fix:** core out thick sections (pockets from the back), or use ribs for stiffness.

### DC-03 — Draft angles

| Surface | Base draft | Add for depth |
|---|---|---|
| Outside wall (cavity side) | **1.5°** per side | +0.5° per extra 25 mm |
| Inside wall (core side) | **2.5°** per side | +0.5° per extra 25 mm |
| Textured surface | +1–2° | per texture depth |

- Die casting needs more draft than injection molding: hot metal shrinks onto cores.
- 0° draft on a vertical wall means a stuck part or a slider.
- **Fix:** add draft; inside surfaces are more critical.

### DC-04 — Fillets and corners

- Inside corner fillet radius **≥ 0.5× wall** (typical 1–2 mm).
- Outside corners small radius (R0.5–1 mm) — avoids die cracking.
- Sharp corners cause stress concentration, die erosion and fill problems.
- **Fix:** fillet everything; inside R ≥ 0.5× wall.

### DC-05 — Ribs

- Rib thickness **0.6–0.8× wall** (not thicker — sink / porosity risk).
- Rib height **≤ 3× wall**; spacing ≥ 2× rib thickness; base fillet; draft 1.5–2° per side.
- Ribs are the cheap way to stiffen without adding wall thickness.
- **Fix:** reduce rib thickness to ≤ 0.8× wall.

### DC-06 — Bosses

- Boss wall thickness **0.6–0.8× wall**.
- Base fillet radius ≈ 0.25–0.5× boss diameter; draft 1.5–2°.
- Tall bosses should be hollow / cored (core pin) or supported.
- **Fix:** hollow the boss or make it shorter.

### DC-07 — Cored holes

- Holes are formed by core pins — must open along the die draw direction.
- Depth **≤ 2× Ø** standard; **2–3× Ø** needs careful pin design; deeper → drill after.
- Minimum cored hole Ø: about **2 mm** for aluminium, 1.2 mm for zinc.
- Hole edge distance ≥ 1× Ø from the wall.
- **Fix:** keep hole depth ≤ 2–3×Ø, or drill/machine after casting.

### DC-08 — Undercuts

- Every undercut needs a slide → die cost, cycle time and flash risk.
- External undercut → slide; internal undercut → slide / collapsible core.
- Avoid with redesign; if unavoidable, count and price the slides explicitly.
- **Fix:** move the feature to the parting line or to a machined operation.

---

## Porosity, gating and die

### DC-09 — Porosity and hot spots

Porosity comes from **isolated thick sections** and trapped gas:

- Keep walls uniform; core out thick bosses; add ribs instead of a thick plate.
- Avoid big isolated masses far from the gate — they freeze last (shrinkage cavity).
- Thick sections (＞4.5 mm Al) need special process (slow shot, local squeeze, vacuum)
  or must be machined out.
- **Fix:** run a filling/solidification simulation; redesign thick regions.

### DC-10 — Parting line, flash and gating

- Parting line should lie on a **flat edge** that can be trimmed cleanly; hidden from
  the visible face if possible.
- Gate location decides fill, weld lines and where the biscuit is trimmed.
- Trim die / saw / tumbling removes flash — watch thin features.
- **Fix:** show the intended parting line and gate on the drawing.

### DC-11 — Machining allowance

- Faces that will be machined need **0.5–1.5 mm** of extra metal (0.5 mm small faces,
  1 mm typical, 1.5 mm on distorted areas).
- Do not put tight tolerances on as-cast faces.
- Draft on cast walls is still needed even if the face is later machined.
- **Fix:** add machining allowance to all machined faces; note datum faces.

### DC-12 — Casting tolerances

- Casting tolerances are looser than CNC machining tolerances.

| Dimension (mm) | Typical casting tolerance |
|---|---|
| ≤ 25 | ±0.15 mm |
| 25 – 100 | ±0.25 mm |
| 100 – 300 | ±0.40 mm |
| > 300 | ±0.60 mm |

- Tighter tolerances are achieved by **machining after casting** (ream, bore, face).
- Angular tolerance typically ±0.5–1°.
- **Fix:** call out only the functional faces tight; machine them.

### DC-13 — Ejector pins and die marks

- Ejector pin marks appear on the core-side face — plan them on non-cosmetic areas.
- Gate vestige marks the part where the biscuit is cut.
- **Fix:** mark allowed ejector areas on the drawing.

### DC-14 — Die thermal / cooling design

- Deep thin features cool fast; thick sections stay hot — balance cooling.
- Wear: hot spots and gate erosion limit die life (50k–100k+ shots for Al dies).
- **Fix:** add ribs / bosses only where needed; avoid knife edges.

### DC-15 — Surface finish and post-processing

- As-cast surface: shot-blasted or tumbled (Ra ~3–6 µm typical).
- Porosity may show after polishing/anodize — use good metal condition for
  cosmetic / anodized parts, or paint instead.
- Common: tumbling, shot blast, vibratory deburr, painting/powder coat, machining.
- **Fix:** state which surfaces are cosmetic and which get coating.

### DC-16 — Heat treatment / stress relief

- Some aluminium castings get T6 / stress relief — warpage risk after heat treat.
- Specify heat treatment and any machining-after-heat-treatment order.

### DC-17 — Insert and assembly features

- Cast-in inserts: brass / steel inserts cast in place (no machining after).
- Self-tapping screws into cast bosses: follow thread-maker's boss size.
- Snap fits and hinges: brittle cast alloys are less forgiving than plastics.

### DC-18 — Design sanity

- Is the wall uniform, or is there a thick hot spot?
- Is every vertical wall drafted inside & outside?
- How many slides? Count and price them.
- Are tolerances realistic for as-cast? Could a post-machining step be cheaper?
- Is the volume enough for die casting (typically **> 3,000–5,000 pcs**)?

---

## Cost notes

HPDC cost = **die (NRE)** + **part price**:

1. **Die** — steel, cavities, slides, gate design, thermal/cooling; high one-off.
2. **Cycle time** — wall thickness, section cooling; thick = slow.
3. **Alloy & weight** — ADC12 cheap; A380 middle; magnesium lighter but costlier.
4. **Scrap / remelt** — runner & biscuit are usually remelted (in-house recycle).
5. **Secondary ops** — trim, deburr, tumble/shot blast, machining, coating.
6. **Quantity** — die amortised; low volume → sand casting, gravity casting or CNC.

Cheapest wins: uniform thin walls, adequate draft, no slides, simple 2-plate die,
loose as-cast tolerances, machine only critical faces.

> AI生成
