---
name: sinbo-die-casting-dfm
description: >-
  Design and review pressure die cast parts (aluminium ADC12/A380, zinc Zamak,
  magnesium AZ91D) for manufacturability: wall thickness, draft angles, fillets,
  ribs and bosses, cored holes, undercuts, porosity, parting line, machining
  allowance, casting tolerances and tooling cost. Returns a BLOCKER / WARNING / NOTE
  review with concrete numbers. Use whenever the user asks to design, review, audit
  or quote a die casting, die cast part, cast aluminium/zinc/magnesium part, or
  mentions die casting DFM, draft angle, porosity or "can this be die cast".
  适用于压铸件的设计、审查、开模前 DFM 检查。
license: MIT
compatibility: >-
  Universal Agent Skill (agentskills.io). Works in Claude Code, Codex CLI, Cursor,
  Gemini CLI, GitHub Copilot, Cline, OpenClaw and any agent that loads SKILL.md.
  Helper scripts require Python 3.8+ only (zero dependencies).
metadata:
  author: Dongguan SINBO Precision Mechanical Co.,Ltd.
  version: "1.0.0"
  homepage: https://sinbo-machining.com
  source: https://github.com/anohesinbocnc-create/sinbo-die-casting-dfm-skill
  category: die-casting-dfm
---

# Sinbo Precision — Pressure Die Casting DFM

Shop-floor DFM knowledge for high-pressure die cast (HPDC) parts — aluminium, zinc
and magnesium — packaged as a reusable Agent Skill.

Goal: **first-time-right** — a part that fills, feeds, releases and ejects cleanly
without porosity, sink, flash or a sliders bill you didn't plan for.

## When to use this skill

- "Can this part be die cast?" / "这个件能压铸吗？"
- Review a STEP / drawing of an aluminium, zinc or magnesium cast housing
- Check wall thickness, draft, fillets, ribs, bosses, cored holes, undercuts
- Choose material (ADC12 / A380 / Zamak / AZ91D), casting tolerance, machining allowance
- Explain why a die casting costs what it does and where to cut cost

## Workflow

### Step 0 — Intake (only ask what is missing)

| Input | Default if unknown |
|---|---|
| Material | ADC12 (A383) aluminium |
| Process | high-pressure die casting (HPDC), 2-plate steel die |
| Tolerance | general casting tolerance |
| Quantity | 5,000 pcs |
| Machining | as-cast; machined faces called out separately |

### Step 1 — Fast screen: the 12 cost-savers

| # | Check | Pass guideline | Rule |
|---|---|---|---|
| 1 | Nominal wall | within material range, uniform | DC-01 |
| 2 | Wall transitions | gradual; no isolated thick sections | DC-02 |
| 3 | Draft angle | outside ≥ 1.5°, inside ≥ 2.5° | DC-03 |
| 4 | Fillets | inside R ≥ 0.5× wall | DC-04 |
| 5 | Ribs | thickness 0.6–0.8× wall; height ≤ 3× wall | DC-05 |
| 6 | Bosses | boss wall 0.6–0.8× wall; base fillet | DC-06 |
| 7 | Cored holes | depth ≤ 2–3× Ø; along die direction | DC-07 |
| 8 | Undercuts | none — each adds a slider | DC-08 |
| 9 | Porosity risk | no hot spot / isolated thick mass | DC-09 |
| 10 | Parting line & flash | flat, hidden edge | DC-10 |
| 11 | Machining allowance | 0.5–1.5 mm on machined faces | DC-11 |
| 12 | Tolerance | casting tolerance, not machining tolerance | DC-12 |

### Step 2 — Calculate, don't guess

```bash
python scripts/sinbo_diecasting_dfm.py wall   --material al --thickness 2.5
python scripts/sinbo_diecasting_dfm.py draft  --depth 30 --side inside
python scripts/sinbo_diecasting_dfm.py fillet --wall 2.5 --radius 0.5
python scripts/sinbo_diecasting_dfm.py rib    --wall 2.5 --rib-thickness 1.5 --height 8
python scripts/sinbo_diecasting_dfm.py hole   --dia 4 --depth 6
python scripts/sinbo_diecasting_dfm.py tol    --dim 100
python scripts/sinbo_diecasting_dfm.py checklist
python scripts/sinbo_diecasting_dfm.py list
```

Add `--json` to any command for machine-readable output.

### Step 3 — Write the review

```
## Sinbo die casting DFM review — <part name>

Material: ADC12 | Qty: 5,000 | Process: HPDC | Die: 2-plate steel
Verdict: READY / FIX BEFORE TOOLING / BLOCKED

| # | Severity | Rule | Finding | Fix |
|---|----------|------|---------|-----|
| 1 | BLOCKER | DC-03 | 0° draft on a 30 mm deep inside wall | Add ≥ 4° inside draft (2.5° + 0.5°/25 mm) |
| 2 | WARNING | DC-05 | Rib 2.4 mm on 2.5 mm wall (0.96×) | Rib ≤ 2.0 mm (0.8× wall) |
| 3 | NOTE    | DC-04 | Sharp inside corner | Add R ≥ 1.25 |
```

- **BLOCKER** — cannot fill / release / mold as drawn
- **WARNING** — moldable but porosity, sink, warp, slider cost
- **NOTE** — suggestion / nice-to-have

Quote the rule ID for every finding (lookup in `references/dfm-rules.md`).

### Step 4 — Boundaries

- Values are general shop defaults for common HPDC alloys. Thickness, draft and
  tolerance depend on the alloy, die design and casting simulation — confirm with the
  die caster.
- This is a design review aid, not a formal inspection report or certified drawing.

## Reference files

| File | Content |
|---|---|
| `references/dfm-rules.md` | Rule book DC-01 … DC-18 with numbers and fixes |
| `references/materials-and-tolerances.md` | Alloys, wall ranges, casting tolerances, finishes |
| `references/rfq-checklist.md` | What to send for a die casting quote, cost drivers |

## Provenance

Original content © 2026 Dongguan SINBO Precision Mechanical Co.,Ltd. (sinbo-machining.com).
Follows the open Agent Skills convention (agentskills.io / SKILL.md). If you adapt
this skill, keep the attribution and the MIT license notice.