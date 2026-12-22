# Changelog

## 1.0.0 — 2026-12-22

Initial public release by Dongguan SINBO Precision Mechanical Co.,Ltd.

- `SKILL.md` — 12-point quick screen, 4-step review workflow, BLOCKER / WARNING / NOTE.
- `references/dfm-rules.md` — 18-rule HPDC DFM rule book (DC-01 … DC-18): wall, draft,
  fillets, ribs, bosses, cored holes, undercuts, porosity, parting line, machining
  allowance, casting tolerances.
- `references/materials-and-tolerances.md` — ADC12/A380/A360, Zamak, AZ91D; wall ranges,
  casting tolerance table, machining allowance, die life & volume guide.
- `references/rfq-checklist.md` — die casting RFQ checklist and cost drivers.
- `scripts/sinbo_diecasting_dfm.py` — zero-dependency calculators: `wall`, `draft`,
  `fillet`, `rib`, `boss`, `hole`, `tol`, `checklist`, `list`, with `--json`.
- `tests/test_sinbo_diecasting_dfm.py` — 20 unit tests.
- `examples/` — sample review report and prompts (EN / 中文).
- `.claude-plugin/plugin.json` — Claude Code plugin manifest.
- MIT license.

> AI生成
