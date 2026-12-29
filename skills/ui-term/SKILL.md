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
- 「鼠标经过叠卡只轻轻浮起一点不扰乱页面，点一下这张卡才前抬翻面、其他卡片同步稍稍退后让焦点」→ **两级反馈空间叠卡（`Tiered Spatial Feedback: Subtle Hover Lift vs Focus Flip & Recede`）**
- 「点资料库里的色板或字体，右侧预览和文件信息同步更新，点复制按钮立刻变完成态停一会儿再恢复」→ **资料库一选多更 + 原位定时复制确认（`Inspector Multi-Slot Sync & Timed Copy Feedback`）**
- 「切换图片时别硬换，让右侧卡片先快转到 90 度侧面偷偷换上新图和资料，再慢一点转回正面；换色只换色带别糊掉照片」→ **90° 侧面隐身换图（`Asymmetric 90° Edge-Swap Flip`）+ 局部色带换肤（`Band-Only Tint Swap`）**
- 「一幅画切成五条竖切片错落排着，悬停慢慢回正对齐；切下一幅时五条切片从下往上紧凑接力揭开、不要让人干等」→ **五切片悬停回正 + 紧凑错峰遮罩揭开（`Vertical Sliced Gallery Hover-Align & Compact Stagger Mask Reveal`）**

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
- 「点图标时不要直接换图，让线条旋转重组平滑变成另一个图标（如菜单变叉、播放变暂停、太阳变月亮）」→ **状态变形图标（`State Morph Icon` / `SVG Stroke Morph`）**
- 「点完发送纸飞机飞出去、或者列表清空后空盒子图标轻轻晃一下给个反馈」→ **一次性操作反馈图标（`Action Motion Feedback Icon` / `Lordicon` / `Lottie`）**

### 4. 数据看板与控件（Dashboard & Controls）
- 「左边大卡压住重点，右边小卡错落排开」→ **非对称双列大卡主位（`Asymmetric Bento Grid`）**
- 「点左上状态筛选下面表格，点表格某行右边操作卡同步切换」→ **状态筛选 → 表格 → 右侧固定操作区联动链（`Zoned Filter-Table-Inspector Sync`）**
- 「中间大星图/拓扑，左右窄信息栏，底下拖时间轴全页跟着变」→ **中轴观测布局 + 时间轴全局预览（`Center-Axis Observatory + Scrubber Timeline`）**
- 「鼠标在密柱状图上横扫，竖线和数字跟着走，左边柱子亮右边暗」→ **跟手读数柱状图（`Scrubbing Bar Chart`）**
- 「不用下拉框，改成一格一格拖动吸附的滑条」→ **分档弹性吸附滑块（`Snapping Level Slider`）**
- 「进页面数字先滚到位，再画曲线，最后填面积和环图」→ **数据与路径错峰入场（`Staggered Metric & SVG Path Reveal`）**

### 5. 移动端 App 引导页、排版与横向列表（Mobile App Onboarding, Layout & Carousels）
- 「封面和文字居中对齐，下面大黑按钮别占满一整行、改小成居中胶囊，别抢主图风头」→ **中轴网格对齐 + 次要按钮降权（`Grid Alignment & CTA De-emphasis`）**
- 「几张封面像扇子一样错开叠放，最前面那张微微歪一点，中间播放键固定不动别跟着滑走」→ **扇形层叠卡片（`Fanned Card Stack`）+ 外置固定前景控件（`Decoupled Fixed Control`）**
- 「App 首页上面三张主推海报叠在一起往外斜，下面模板列表保持规整平铺，一眼分清主次」→ **层叠与平铺布局形态对比（`Layout Contrast: Fanned Hero vs Flat Grid`）**
- 「横排卡片别刚好放满，让最后一张卡在屏幕右边露出一小半，不用写箭头就知道能左滑」→ **局部露出（`Partial Card Reveal`）**
- 「横滑卡片松手后，卡片左边自动吸住对齐上面标题的左边缘，不要停得歪歪扭扭」→ **对齐标题基准线的温和滚动吸附（`Baseline-Aligned Scroll Snap` via `scroll-snap-type: x proximity` + `scroll-padding-left`）**
- 「叠放卡片轻轻拖一下松手会弹回原位，往左滑过阈值顶卡划走、后面那张自动顶上来、剩余数量跟着减一」→ **阈值滑卡堆与后卡递补（`Swipe Deck Threshold, Spring-Back & Stack Advance`）**
- 「点列表里的小图直接原地放大展开成详情页大图，文字随后出来；点返回时这张大图顺滑收回列表原位」→ **列表到详情共享容器双向接力（`Bidirectional List-to-Detail Container Transform`）**
- 「清单还是空的时别留一片空白，给一个醒目按钮直接跳回发现页，跳回去后内容依次浮现出来」→ **空状态直达引导与错峰入场闭环（`Empty-State Action Guide & Staggered Return`）**
- 「首屏不要塞一堆功能，把主图放大叠在超大背景标题前面，边缘快贴到屏幕边做出张力」→ **单一视觉焦点 + 主体越界压字（`Focal Point & Subject-Over-Type Edge Bleed`）**
- 「深色背景压暗，中间打一个柔和光圈看得清画面细节，高亮颜色只给斜体重点词和底部右滑按钮」→ **低明度局部光晕（`Atmospheric Spotlight`）+ 按用途分色（`Role-Based Single Accent`）**
- 「像杂志封面那样暖白纸感底色，照片靠右、左边竖排小字，粗衬线大字轻压图片底边，换照片版式也不变」→ **杂志非对称排版 + 冻结复用版心（`Editorial Asymmetry & Frozen Grid Baseline`）**
- 「翻引导页别整页硬滑走，让同一张照片从满屏大图缩成微斜相纸，再旋正落进相册格子里，说明字晚一点出来」→ **跨屏共享元素形态转场（`Shared Element Morph Transition`）+ 错峰文案入场（`Staggered Copy`）**
- 「三屏引导页翻页时，顶部跳过、进度点和底部按钮位置完全不动，只换中间插画和字，最后点完往上收起进首页」→ **多屏动静分离固定框架（`Persistent Chrome & Fixed CTA Anchor`）+ 向上收起入场（`Slide-Up Dismiss to Home`）**
- 「底部悬浮浅色胶囊导航，中间放大一个黑圆加号按钮，点开在底栏上面浮出毛玻璃发布框，发完收起同步刷新页面」→ **悬浮胶囊底栏 + 中央主操作毛玻璃弹层（`Floating Capsule + Center Modal CTA`）**
- 「底部导航不要五等分，拆成左右两个独立胶囊中间留空，左边放核心页、右边放通知和头像，点头像亮一圈白环且和左边互斥单选」→ **分组式双胶囊底栏 + 共享单选与头像外环（`Split-Group Floating TabBar & Avatar Focus Ring`）**
- 「浅色悬浮底栏不要厚重选中底色，只在顶部边缘用一根细黑线平滑滑过去，下面图标和字留在原位不动」→ **极简顶部滑动指示线底栏（`Minimal Top-Line Indicator TabBar`）**
- 「深色半透明悬浮底栏只放 4 个常用纯图标，其余设置和历史收进最右边六点菜单，点开往上滑出工具面板、选完自动收起且不丢当前页」→ **半透明底栏 + 独立状态展开式工具托盘（`Glass Pill + Decoupled Expandable Tool Tray`）**

### 6. 苹果式精密、拟物与暗黑微光控件（Kinetic, Tactile & Dark Controls）
- 「转旋钮不要绕圈遮住刻度，手指上下滑动就能顺逆时针转，按下不跳数、中间数字保持水平，靠近整档自动吸住、微抖不动」→ **垂直手势映射旋钮 + 滞回磁性吸附（`Vertical-Drag Rotary Dial with Hysteresis Detent`）**
- 「硬件风格按键不要夸张缩放回弹，点中时键帽微沉、底部阴影变窄、上方小灯亮起，旧按键抬起熄灯，松手保持选中」→ **机械键帽光影下沉 + LED 锁定态（`Tactile Keycap Depression & LED Latching`）**
- 「多格矩阵里已选中的和当前播放到的位置要分清：已选涂深色，播到已选格整格亮橙色，播到空格只亮橙色边框，播完恢复」→ **填充与描边双独立状态正交矩阵（`Orthogonal Dual-State Matrix: Fill vs Stroke`）**
- 「切分段标签时，文字不动，后面滑块一边滑一边像橡皮筋拉长，跨的格越多拉得越长，到位收回原宽」→ **距离耦合弹性拉伸标签（`Distance-Coupled Elastic Pill Switcher`）**
- 「重要操作按钮按下微缩，按住不放外圈进度条和百分比一起涨，提前松手退回归零，按满一圈才变对勾」→ **四态防误触长按确认（`Four-State Hold-to-Confirm Button`）**
- 「点赞时爱心压扁再弹起变红、数字往上滚加一；取消时变空心、数字往下滚减一」→ **图标微弹 + 语义双向滚动计数（`Squash-Pop Icon & Directional Rolling Counter`）**
- 「翻牌数字从 42 变 43 只翻个位，从 49 变 50 十位和个位一起翻，没变的位别乱动」→ **逐位对比翻页计数（`Per-Digit Diff Split-Flap Counter`）**
- 「鼠标滑过卡片微微跟着倾斜反高光但不翻面，点一下才绕中轴 3D 翻过去，移开鼠标别自己翻回来」→ **悬停全息微倾与点击翻面解耦（`Decoupled Holographic Hover Tilt & Tap-to-Flip`）**
- 「点开搜索命令栏列表往下展开，边输边筛、回车执行后收起并在底下闪一下结果，输入框始终固定在原位」→ **原位锚定命令搜索面板（`Anchored Morphing Command Palette`）**
- 「拖均衡器一根推子曲线跟着动并取消预设高亮，在命令栏输预设名回车和直接点预设按钮的动画轨迹完全一模一样」→ **单数据源多控件同源联动（`Single-Source Multi-Widget Sync`）**
- 「环形倒计时用同一份毫秒时间同步驱动数字（向上取整）和外圈渐变弧长，暂停同时停住、继续从原位续跑，归零补满环切对勾且可点击重启」→ **单时间源四态环形计时器（`Single-Clock Four-State Focus Timer`）**
- 「加减调节按钮到上限或下限时自动变暗禁点，不用弹报错提示就能看出调到头了」→ **边界自表达步进器（`Boundary-Aware Dimmed Stepper`）**
- 「星级评分鼠标划过只预览高亮、移开变回原来的分数，真正点击才提交并短暂显示一下感谢提示」→ **预览与提交分离星级评分（`Preview-Then-Commit Star Rating`）**
- 「暗黑开关用细渐变描边，关闭时边缘暗下去、打开亮起来，滑块和状态字同步切；搜索框每打一个字下面结果数就实时变小」→ **亮度联动微光开关（`Luminance Glow Switch`）+ 逐字收敛计数搜索（`Live-Count Search`）**
