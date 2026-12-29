# 滚动叙事与页面重组（Scroll & Storytelling）
- 「滚到这一段画面停住不动」→ **滚动固定内容区域（`Pinned Section` / `Sticky Scroll Stage`）**
- 「主图钉在中间，滚文字时主图放大移到对应部位并圈出重点」→ **滚动钉住叙事（`Sticky Scroll Story`）**
- 「往下滑时，卡片一张张往前倒，左边字跟着换」→ **① 滚动固定区域（`Pinned Section`）+ ② 卡片逐张向前翻转（`Card Flip`）+ ③ 左侧文案同步切换（`Synced Copy`）**
- 「往下滚时，一条曲线/流程线跟着慢慢画出来，刻度亮起来」→ **滚动驱动路径绘制（`Scroll-Driven SVG Path Draw`）+ 节点刻度点亮（`Progressive Tick Highlight`）**
- 「同一批卡片滚到下一屏变成斜向阶梯，再往下连成长廊」→ **滚动驱动布局形态重组（`Scroll-Driven Layout Morph` / `Shared Element Choreography`）**
