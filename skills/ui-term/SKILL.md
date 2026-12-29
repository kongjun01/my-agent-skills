---
name: ui-term
description: Translate vague, plain-language UI, layout, or animation descriptions ("大白话") into precise, actionable Chinese + English UI/UX design terminology and implementation specs. Use whenever the user describes a visual effect, scroll behavior, hover interaction, or layout in casual words and wants accurate design terms or an AI-ready prompt before writing code.
---

# UI Term（大白话 → 专业设计术语翻译器）

把脑子里有画面但说不清专业词的「大白话」，精准翻译成 AI 与工程师一眼能落地的**标准设计术语 + 可执行描述词**。

## 一、硬性行为约束

1. **默认只翻译，不直接改代码**：除非用户明确要求「按这几条直接改代码」，否则只输出结构化术语拆解与可执行指令，等用户确认（如「按这三条改这一段」）后再动手实现。
2. **拆成 2–4 条原子效果**：把一句模糊描述拆成可逐条验收的原子机制（容器/触发方式 + 核心动效/布局 + 联动反馈），每条必须给出「中文准确描述 + 标准英文术语」。
3. **优先复用个人库里的成熟模式**：若描述命中 `design-playbook` 或 `admin-design-playbook` 已收录的模式，直接标注对应术语名称，方便后续联动落地。

## 二、标准输出格式

收到用户的大白话后，固定按以下结构回复（简洁、零废话）：

```markdown
### 更准确的设计描述
1. <原子机制 1>（`<English Term>`）
2. <原子机制 2>（`<English Term>`）
3. <原子机制 3>（`<English Term>`）

### 可直接发给 AI 的执行指令
> <一段 2–4 句、包含触发条件、动效曲线/节奏与联动边界的精炼指令>

（可选）对应已收录参考：`<skill-name> / <reference-file>`。需要直接按这几条改代码时回复「按这几条改」即可。
```

---

## 三、常用大白话 → 标准设计术语速查字典

### 1. 滚动叙事与页面重组（Scroll & Storytelling）
- 「滚到这一段画面停住不动」→ **滚动固定内容区域（`Pinned Section` / `Sticky Scroll Stage`）**
- 「主图钉在中间，滚文字时主图放大移到对应部位并圈出重点」→ **滚动钉住叙事（`Sticky Scroll Story`）**
- 「往下滑时，卡片一张张往前倒，左边字跟着换」→ **① 滚动固定区域（`Pinned Section`）+ ② 卡片逐张向前翻转（`Card Flip`）+ ③ 左侧文案同步切换（`Synced Copy`）**
- 「往下滚时，一条曲线/流程线跟着慢慢画出来，刻度亮起来」→ **滚动驱动路径绘制（`Scroll-Driven SVG Path Draw`）+ 节点刻度点亮（`Progressive Tick Highlight`）**
- 「同一批卡片滚到下一屏变成斜向阶梯，再往下连成长廊」→ **滚动驱动布局形态重组（`Scroll-Driven Layout Morph` / `Shared Element Choreography`）**

### 2. 卡片、列表与网格动效（Cards & Grids）
- 「打开页面卡片沿着弧线一张张滑进来」→ **弧线错峰入场（`Arc Stagger Intro`）**
- 「鼠标停在某张卡上它抬起放大，旁边卡片顺势让开」→ **焦点抬升与邻卡联动（`Focused Card Lift & Neighbor Dock/Displacement`）**
- 「点分类筛选，不相关的缩小淡出，剩下的平滑重新排队」→ **筛选平滑重排网格（`Animated Filter Grid` / `FLIP Layout Transition`）**
- 「文字列表鼠标滑过哪行，旁边浮出对应图片跟着走」→ **悬停跟随预览图（`Hover Image Reveal`）**
- 「悬停卡片时颜色从右上角箭头位置圆圈扩开、文字反色」→ **角落扩散悬停（`Corner Fill Hover` via `clip-path: circle`）**
- 「不跳页，卡片原地 3D 翻到背面看详情」→ **原地 3D 翻面（`3D Flip to Reveal`）**
- 「卡片底部有虚线撕口，往下拉过一半展开详情」→ **下拉撕口展开（`Pull Down Reveal`）**

### 3. 导航、弹窗与微交互（Nav, Popups & Micro-Interactions）
- 「顶栏去掉底色和边线，直接融在渐变背景上」→ **透明顶栏（`Transparent Nav`）**
- 「顶栏只显示图标，选中哪个才把文字展开」→ **当前项展开标签（`Expanding Tab` / `Expanding Icon Button`）**
- 「鼠标滑过顶栏，后面的圆角底色像液体/滑块一样跟着滑过去」→ **导航悬停指示块（`Sliding Nav Highlight`）**
- 「主菜单放右边一整条亮色图标轨，左边整块留给看板」→ **右侧竖轨菜单（`Right Rail`）**
- 「侧边栏只留图标，鼠标停上去右侧冒出名字气泡」→ **图标轨加悬停提示（`Icon Rail + Tooltip`）**
- 「菜单旁边竖排几个圆按钮，点一下原地新建/导出不跳页」→ **快捷操作列（`Quick Actions`）**
- 「背景毛玻璃渐进模糊，卡片微缩浮起，落定后数字和圆环再动」→ **毛玻璃浮层（`Frosted Glass Sheet`）+ 落定延迟节奏（`Settle-Then-Animate`）**
- 「点完按钮收缩成圆、画对勾、炸出小粒子、再变回文字」→ **四段式完成反馈按钮（`Done Burst Button`）**
- 「点击深浅色按钮，新主题从按钮位置像圆圈一样铺满全屏」→ **圆形扩散换肤（`Circular Theme Reveal` via `View Transitions` + `clip-path`）**
- 「鼠标还没碰到按钮，按钮就轻轻被吸过来，离开弹回去」→ **磁吸按钮（`Magnetic Button`）**
- 「隐藏鼠标箭头，改成一个小圆点，移到大图上变大圆写着查看」→ **情境光标（`Contextual Cursor`）**

### 4. 数据看板与控件（Dashboard & Controls）
- 「左边大卡压住重点，右边小卡错落排开」→ **非对称双列大卡主位（`Asymmetric Bento Grid`）**
- 「点左上状态筛选下面表格，点表格某行右边操作卡同步切换」→ **状态筛选 → 表格 → 右侧固定操作区联动链（`Zoned Filter-Table-Inspector Sync`）**
- 「中间大星图/拓扑，左右窄信息栏，底下拖时间轴全页跟着变」→ **中轴观测布局 + 时间轴全局预览（`Center-Axis Observatory + Scrubber Timeline`）**
- 「鼠标在密柱状图上横扫，竖线和数字跟着走，左边柱子亮右边暗」→ **跟手读数柱状图（`Scrubbing Bar Chart`）**
- 「不用下拉框，改成一格一格拖动吸附的滑条」→ **分档弹性吸附滑块（`Snapping Level Slider`）**
- 「进页面数字先滚到位，再画曲线，最后填面积和环图」→ **数据与路径错峰入场（`Staggered Metric & SVG Path Reveal`）**

### 5. 移动端 App 排版与横向列表（Mobile App Layout & Carousels）
- 「封面和文字居中对齐，下面大黑按钮别占满一整行、改小成居中胶囊，别抢主图风头」→ **中轴网格对齐 + 次要按钮降权（`Grid Alignment & CTA De-emphasis`）**
- 「几张封面像扇子一样错开叠放，最前面那张微微歪一点，中间播放键固定不动别跟着滑走」→ **扇形层叠卡片（`Fanned Card Stack`）+ 外置固定前景控件（`Decoupled Fixed Control`）**
- 「App 首页上面三张主推海报叠在一起往外斜，下面模板列表保持规整平铺，一眼分清主次」→ **层叠与平铺布局形态对比（`Layout Contrast: Fanned Hero vs Flat Grid`）**
- 「横排卡片别刚好放满，让最后一张卡在屏幕右边露出一小半，不用写箭头就知道能左滑」→ **局部露出（`Partial Card Reveal`）**
- 「横滑卡片松手后，卡片左边自动吸住对齐上面标题的左边缘，不要停得歪歪扭扭」→ **对齐标题基准线的温和滚动吸附（`Baseline-Aligned Scroll Snap` via `scroll-snap-type: x proximity` + `scroll-padding-left`）**
