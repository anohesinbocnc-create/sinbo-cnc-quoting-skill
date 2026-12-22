# Example prompts

## English

- "Quote this CNC part: 6061-T6 120×80×30 mm, 35 min cycle, $30/h, setup 1.5 h,
  bead blast $3, material $4.5/kg, margin 35 %."
- "Give me price breaks for 1 / 10 / 100 / 1000 pcs."
- "Why is this part $94 at 1 pc but $39 at 10 pcs?"
- "How do I make this part 20 % cheaper?"
- "Compare machining vs injection molding for 2,000 pcs of this ABS cover."
- "What's the blank size and material cost for a 120×80×30 aluminium block?"

## 中文

- "帮我报一下这个 CNC 件：6061-T6，120×80×30 mm，35 分钟节拍，机时 $30/h，装夹 1.5h，喷砂 3 元，材料 4.5 元/kg，利润 35%。"
- "给我 1 / 10 / 100 / 1000 件的价格阶梯。"
- "为什么 1 件 94 元、10 件只要 39 元？"
- "怎么改能便宜 20%？"
- "2000 件 ABS 外壳，CNC 加工和注塑哪个划算？"
- "120×80×30 铝块的毛坯尺寸和材料费是多少？"

## Tips

- Always state **machine rate, setup hours, finish, material price, margin** — the
  script uses them as-is and doesn't pretend they're facts.
- Give removed volume (or blank + final dims) for the time estimate; CAM cycle time is
  better if you have it.
- Say the quantity range you care about so the setup amortisation makes sense.

> AI生成
