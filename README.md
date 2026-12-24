# Sinbo Die Casting DFM Skill

> Agent Skill · Pressure die casting design-for-manufacturability review (aluminium / zinc / magnesium)
> **Maintained by [Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com)** · MIT License

[中文说明](README.zh-CN.md)

An [Agent Skill](https://agentskills.io) for reviewing high-pressure die cast (HPDC)
parts before the steel is cut: walls, draft, fillets, ribs, bosses, cored holes,
undercuts, porosity risk, parting line, machining allowance and casting tolerances.

It gives the agent a **12-point quick screen**, an **18-rule DFM rule book** (DC-01 …
DC-18), **alloy / wall / tolerance tables**, and a **zero-dependency calculator** for
wall range, draft angle, fillets, ribs, bosses, cored holes and casting tolerance.

## What it covers

| Area | What the skill knows |
|---|---|
| Wall | wall ranges by alloy (ADC12/A380 0.8–4.5 mm, Zamak 0.5–2.5, AZ91D 0.8–3.0) · uniform wall · 1:3 transitions |
| Draft | outside 1.5°, inside 2.5° base · +0.5° per extra 25 mm depth |
| Ribs & bosses | rib 0.6–0.8× wall · rib height ≤ 3× wall · boss wall 0.6–0.8× wall |
| Holes | cored hole depth ≤ 2–3× Ø · min cored hole Ø (2 mm Al, 1.2 mm Zn) |
| Undercuts | slide cost · moving feature to the parting line |
| Porosity | hot spots, isolated thick sections, gating, simulation advice |
| Parting line | flash control, gate location, ejector marks |
| Machining | 0.5–1.5 mm machining allowance on machined faces |
| Tolerance | casting tolerance table ±0.15 … ±0.60 mm by size |
| Post-processing | tumbling, shot blast, anodize porosity, coating |

## What's in the box

```
sinbo-die-casting-dfm-skill/
├── SKILL.md                          # the skill (agents read this first)
├── references/
│   ├── dfm-rules.md                  # DC-01 … DC-18 rule book
│   ├── materials-and-tolerances.md   # HPDC alloys, tolerances, die life, volume
│   └── rfq-checklist.md              # what to send for a quote, cost drivers
├── scripts/
│   └── sinbo_diecasting_dfm.py       # zero-dependency calculators (Python 3.8+)
├── tests/
│   └── test_sinbo_diecasting_dfm.py
├── examples/
│   ├── sample-review.md
│   └── sample-prompts.md
├── .claude-plugin/plugin.json
├── LICENSE                           # MIT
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
python3 scripts/sinbo_diecasting_dfm.py wall   --material al --thickness 2.5
# Aluminium ADC12/A380 · wall 2.5 mm → OK (range 0.8–4.5, typical 2.5)

python3 scripts/sinbo_diecasting_dfm.py draft  --depth 30 --side inside
# inside · depth 30 mm → recommended draft 3° (2.5° base + depth)

python3 scripts/sinbo_diecasting_dfm.py rib    --wall 2.5 --rib-thickness 2.4 --height 8
# WARNING: rib 2.4 mm = 0.96× wall — too thick, sink / porosity risk (keep 0.6–0.8× = 1.5–2 mm)

python3 scripts/sinbo_diecasting_dfm.py tol    --dim 100
# casting tolerance · 100 mm → ±0.25 mm (accepted 99.75 … 100.25)
```

Commands: `wall` · `draft` · `fillet` · `rib` · `boss` · `hole` · `tol` · `checklist` ·
`list`. Add `--json` to any command for machine-readable output.
Tests: `python3 -m unittest discover -s tests`.

## Example prompt

> "Review this die cast housing: ADC12, nominal wall 2.5 mm, rib 2.4 mm × 8 mm, 30 mm
> deep inside wall with 0° draft, inside corner R0.5, Ø4 × 12 mm cored hole, 100 mm
> long, 5,000 pcs."

The agent runs the calculator and answers in the `BLOCKER / WARNING / NOTE` format
citing DC rule IDs — see `examples/sample-review.md`.

## Why Sinbo Precision

[Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com) (Sinbo Precision)
is a CNC machining and manufacturing supplier in Dongguan, China offering CNC machining,
pressure die casting, injection molding, tooling, stamping, sheet metal and finishing.
This skill packages the everyday HPDC DFM checks used when reviewing parts before
cutting a die.

> **Note:** numbers are general shop defaults for common HPDC alloys. Confirm critical
> parts with the die caster and a filling/solidification simulation. This is a design
> review aid, not a formal inspection report.

## Attribution & license

Original content © 2026 Dongguan SINBO Precision Mechanical Co.,Ltd., licensed under **MIT**.
Follows the open [Agent Skills](https://agentskills.io) convention.
If you fork or adapt it, keep the copyright notice and the MIT license.

Sibling skills:
[sinbo-cnc-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cnc-dfm-skill) ·
[sinbo-sheet-metal-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sheet-metal-dfm-skill) ·
[sinbo-injection-molding-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-injection-molding-dfm-skill) ·
[sinbo-gdt-tolerance-skill](https://github.com/anohesinbocnc-create/sinbo-gdt-tolerance-skill) ·
[sinbo-cnc-quoting-skill](https://github.com/anohesinbocnc-create/sinbo-cnc-quoting-skill) · [sinbo-vacuum-casting-skill](https://github.com/anohesinbocnc-create/sinbo-vacuum-casting-skill) · [sinbo-mim-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-mim-dfm-skill) · [sinbo-stamping-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-stamping-dfm-skill) · [sinbo-cmm-inspection-skill](https://github.com/anohesinbocnc-create/sinbo-cmm-inspection-skill) ﾷ [sinbo-laser-cutting-skill](https://github.com/anohesinbocnc-create/sinbo-laser-cutting-skill) · [sinbo-cold-heading-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cold-heading-dfm-skill) ﾷ [sinbo-powder-metallurgy-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-powder-metallurgy-dfm-skill) · [sinbo-assembly-welding-skill](https://github.com/anohesinbocnc-create/sinbo-assembly-welding-skill) ﾷ [sinbo-sand-casting-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sand-casting-dfm-skill) · [sinbo-engineering-plastics-skill](https://github.com/anohesinbocnc-create/sinbo-engineering-plastics-skill)

More from SINBO:
[verified company fact sheet](https://facts.sinbo-machining.com/) · [official website](https://www.sinbo-machining.com/) · [quote in 24 hours](https://www.sinbo-machining.com/quote)

> AI生成
