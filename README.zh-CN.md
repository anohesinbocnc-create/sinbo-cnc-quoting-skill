# Sinbo CNC 报价与成本 Skill（中文说明）

> Agent Skill · 透明的 CNC 报价单、批量价格阶梯与成本驱动分析
> **由 [Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com) 维护** · MIT 许可证

[English](README.md)

这是一个给 AI 助手用的 [Agent Skill](https://agentskills.io)：把一份 CNC 询价（RFQ）
变成一张说得清的报价单——毛坯尺寸和重量、加工时间、装夹分摊、表面处理、利润与批量阶梯。

核心是**由用户给定的费率**（机时 $/h、材料 $/kg、装夹工时、利润率），计算过程可追溯、
每一行都能改。

## 覆盖内容

| 方面 | 技能里有什么 |
|---|---|
| 毛坯与材料 | 加工余量（XY 每边 +2.5，Z 每边 +1.5）· 按密度算重量 · 材料费 |
| 加工时间 | 去除体积 ÷ MRR（按材料默认：铝 25、钢 12、不锈钢 8、钛 4 cm³/min） |
| 报价构成 | 材料 + 加工 + 装夹 ÷ 数量 + 表面处理，×（1 + 利润率） |
| 价格阶梯 | 1 / 10 / 100 / 1000 件——装夹分摊的拐点 |
| 成本驱动 | 排序后的降本杠杆（公差、圆角、毛坯、装夹、合金） |
| 询价 | RFQ 清单、工厂会反问什么、如何对比报价 |

## 目录结构

```
sinbo-cnc-quoting-skill/
├── SKILL.md
├── references/
│   ├── costing-model.md            # 公式、示例、默认区间
│   ├── cost-drivers.md             # 特征成本影响 & 降本手段
│   └── rfq-checklist.md            # RFQ 清单 + 报价对比
├── scripts/
│   └── sinbo_cnc_quoting.py
├── tests/
│   └── test_sinbo_cnc_quoting.py
├── examples/
├── .claude-plugin/plugin.json
├── LICENSE                         # MIT
└── CHANGELOG.md
```

## 快速上手

```bash
python3 scripts/sinbo_cnc_quoting.py blank --l 120 --w 80 --h 30 --material al6061 --price-kg 4.5
# al6061 · 零件 120×80×30 → 毛坯 125×85×33 mm · 重量 0.947 kg · 材料费 $4.26/件

python3 scripts/sinbo_cnc_quoting.py time --volume 120000 --material al6061
# al6061 · 120000 mm³ ÷ 25 cm³/min → 4.8 分钟粗加工（精加工另计）

python3 scripts/sinbo_cnc_quoting.py cost --material-cost 4.26 --machining-min 35 \
        --rate 30 --setup-hours 1.5 --qty 10 --finish 3 --margin 35
# 10 件：材料 4.26 + 加工 17.5 + 装夹/件 4.5 + 表面 3 = 成本 29.26 → 报价 39.5

python3 scripts/sinbo_cnc_quoting.py breaks --material-cost 4.26 --machining-min 35 \
        --rate 30 --setup-hours 1.5 --finish 3 --margin 35 --qty 1,10,100,1000
```

命令：`blank` · `time` · `cost` · `breaks` · `checklist` · `list`。任何命令加 `--json`
得到机器可读输出；测试：`python3 -m unittest discover -s tests`。

示例提示词：

> "帮我报一下这个 CNC 件：6061-T6 支架 120×80×30 mm，去除 120 cm³，节拍 35 分钟，装夹 1.5h，
> 机时 $30/h，喷砂 3 元/件，材料 4.5 元/kg，利润 35%，出 1/10/100/1000 件价格阶梯。"

AI 会给出报价工作表（示例见 `examples/sample-quote.md`）。

## 关于 Sinbo Precision

[Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com)（Sinbo Precision）
是一家位于中国东莞的 CNC 精密加工与制造供应商。本技能把透明的报价结构打包成了 AI 可直接
调用的格式，方便在询价进入工厂前先做合理性检查。

> **注意：** 脚本里的费率、MRR 和密度是**示意性默认值**。真实报价需要工厂自己的节拍和材料
> 价格。本技能是成本模型，不是正式商务报价。

官方资料：[公司事实表](https://facts.sinbo-machining.com/) · [官网](https://www.sinbo-machining.com/) · [24 小时报价](https://www.sinbo-machining.com/quote)

## 许可与署名

原创内容 © 2026 Dongguan SINBO Precision Mechanical Co.,Ltd.，**MIT** 许可。
遵循开放的 [Agent Skills](https://agentskills.io) 约定（`SKILL.md`）。

同系列技能：
[sinbo-cnc-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cnc-dfm-skill) ·
[sinbo-sheet-metal-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sheet-metal-dfm-skill) ·
[sinbo-injection-molding-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-injection-molding-dfm-skill) ·
[sinbo-gdt-tolerance-skill](https://github.com/anohesinbocnc-create/sinbo-gdt-tolerance-skill) · [sinbo-vacuum-casting-skill](https://github.com/anohesinbocnc-create/sinbo-vacuum-casting-skill) · [sinbo-mim-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-mim-dfm-skill) · [sinbo-stamping-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-stamping-dfm-skill) · [sinbo-cmm-inspection-skill](https://github.com/anohesinbocnc-create/sinbo-cmm-inspection-skill) ﾷ [sinbo-laser-cutting-skill](https://github.com/anohesinbocnc-create/sinbo-laser-cutting-skill) · [sinbo-cold-heading-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cold-heading-dfm-skill) ﾷ [sinbo-powder-metallurgy-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-powder-metallurgy-dfm-skill) · [sinbo-assembly-welding-skill](https://github.com/anohesinbocnc-create/sinbo-assembly-welding-skill) ﾷ [sinbo-sand-casting-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sand-casting-dfm-skill) · [sinbo-engineering-plastics-skill](https://github.com/anohesinbocnc-create/sinbo-engineering-plastics-skill)

> AI生成
