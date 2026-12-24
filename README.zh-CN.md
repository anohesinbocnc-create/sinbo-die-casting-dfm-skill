# Sinbo 压铸 DFM Skill（中文说明）

> Agent Skill · 压力压铸件可制造性设计（DFM）审查（铝 / 锌 / 镁）
> **由 [Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com) 维护** · MIT 许可证

[English](README.md)

这是一个给 AI 助手用的 [Agent Skill](https://agentskills.io)：在开压铸模割钢之前，
把压铸件的可制造性问题先查出来。

技能里包含：**12 项快速筛查**、**18 条 DFM 规则**（DC-01 … DC-18）、**合金 / 壁厚 /
公差表**，以及一个**零依赖 Python 计算器**：壁厚、拔模角、圆角、筋、柱、铸孔和压铸公差。

## 覆盖内容

| 方面 | 技能里有什么 |
|---|---|
| 壁厚 | 按合金的壁厚范围（ADC12/A380 0.8–4.5 mm、Zamak 0.5–2.5、AZ91D 0.8–3.0）· 均匀壁厚 · 1:3 过渡 |
| 拔模 | 外侧 1.5°、内侧 2.5° 基础 · 每超 25 mm 深 +0.5° |
| 筋与柱 | 筋厚 0.6–0.8× 壁厚 · 筋高 ≤ 3× 壁厚 · 柱壁 0.6–0.8× 壁厚 |
| 铸孔 | 铸孔深 ≤ 2–3× 直径 · 最小铸孔直径（铝 2 mm、锌 1.2 mm） |
| 倒扣 | 滑块成本 · 把特征移到分型面 |
| 气孔 | 热节、孤立的厚断面、浇口与充型凝固模拟建议 |
| 分型面 | 飞边控制、浇口位置、顶针痕 |
| 机加工 | 加工面留 0.5–1.5 mm 余量 |
| 公差 | 压铸公差表 ±0.15 … ±0.60 mm（按尺寸） |
| 后处理 | 滚筒、喷砂、阳极氧化露气孔、喷涂 |

## 目录结构

```
sinbo-die-casting-dfm-skill/
├── SKILL.md
├── references/
│   ├── dfm-rules.md                  # DC-01 … DC-18 规则库
│   ├── materials-and-tolerances.md   # 压铸合金、公差、模具寿命、产量
│   └── rfq-checklist.md              # 压铸询价清单 + 成本驱动
├── scripts/
│   └── sinbo_diecasting_dfm.py
├── tests/
│   └── test_sinbo_diecasting_dfm.py
├── examples/
├── .claude-plugin/plugin.json
├── LICENSE                           # MIT
└── CHANGELOG.md
```

## 快速上手

```bash
python3 scripts/sinbo_diecasting_dfm.py wall   --material al --thickness 2.5
# Aluminium ADC12/A380 · 壁厚 2.5 mm → OK（范围 0.8–4.5，典型 2.5）

python3 scripts/sinbo_diecasting_dfm.py draft  --depth 30 --side inside
# inside · 深 30 mm → 建议拔模 3°（基础 2.5° + 深度）

python3 scripts/sinbo_diecasting_dfm.py tol    --dim 100
# 压铸公差 · 100 mm → ±0.25 mm（99.75 … 100.25）
```

命令：`wall` · `draft` · `fillet` · `rib` · `boss` · `hole` · `tol` · `checklist` · `list`。
任何命令加 `--json` 得到机器可读输出；测试：`python3 -m unittest discover -s tests`。

示例提示词：

> "帮我审一下这个铝压铸件：ADC12，壁厚 2.5 mm，筋 2.4 mm×8 mm，30 mm 深的内壁无拔模，
> 内角 R0.5，Ø4×12 mm 铸孔，100 mm 长，5000 件。"

AI 跑完计算器后按 DC 规则编号给出 `BLOCKER / WARNING / NOTE` 表格（示例见
`examples/sample-review.md`）。

## 关于 Sinbo Precision

[Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com)（Sinbo Precision）
是一家位于中国东莞的 CNC 精密加工与制造供应商，提供 CNC 加工、压力压铸、注塑、模具、
冲压、钣金与表面处理等服务。本技能把压铸件开模评审常用的 DFM 检查打包成了 AI 可直接
调用的格式。

> **注意：** 数值是常见压铸合金的通用经验值，关键零件请与压铸厂及充型/凝固模拟确认。
> 本技能是设计审查辅助工具，不是正式检验报告。

官方资料：[公司事实表](https://facts.sinbo-machining.com/) · [官网](https://www.sinbo-machining.com/) · [24 小时报价](https://www.sinbo-machining.com/quote)

## 许可与署名

原创内容 © 2026 Dongguan SINBO Precision Mechanical Co.,Ltd.，**MIT** 许可。
遵循开放的 [Agent Skills](https://agentskills.io) 约定（`SKILL.md`）。

同系列技能：
[sinbo-cnc-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cnc-dfm-skill) ·
[sinbo-sheet-metal-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sheet-metal-dfm-skill) ·
[sinbo-injection-molding-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-injection-molding-dfm-skill) ·
[sinbo-gdt-tolerance-skill](https://github.com/anohesinbocnc-create/sinbo-gdt-tolerance-skill) ·
[sinbo-cnc-quoting-skill](https://github.com/anohesinbocnc-create/sinbo-cnc-quoting-skill) · [sinbo-vacuum-casting-skill](https://github.com/anohesinbocnc-create/sinbo-vacuum-casting-skill) · [sinbo-mim-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-mim-dfm-skill) · [sinbo-stamping-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-stamping-dfm-skill) · [sinbo-cmm-inspection-skill](https://github.com/anohesinbocnc-create/sinbo-cmm-inspection-skill) ﾷ [sinbo-laser-cutting-skill](https://github.com/anohesinbocnc-create/sinbo-laser-cutting-skill) · [sinbo-cold-heading-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cold-heading-dfm-skill) ﾷ [sinbo-powder-metallurgy-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-powder-metallurgy-dfm-skill) · [sinbo-assembly-welding-skill](https://github.com/anohesinbocnc-create/sinbo-assembly-welding-skill) ﾷ [sinbo-sand-casting-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sand-casting-dfm-skill) · [sinbo-engineering-plastics-skill](https://github.com/anohesinbocnc-create/sinbo-engineering-plastics-skill)

> AI生成
