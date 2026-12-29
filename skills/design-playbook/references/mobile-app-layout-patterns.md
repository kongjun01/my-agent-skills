# 移动端 App 排版层级与横向卡片交互规范（Mobile App Layout & Card Patterns）

- **来源 / 灵感**：移动端 App 视觉排版、手势与页面接力拆解（西瓜同学《如何让 AI 做出有设计师质感的 App》+《AI 做 App 和小程序：从交互细节提升高级审美》去重精炼）
- **适用端**：移动端 App 与小程序（iOS / Android / Flutter / React Native / SwiftUI / 移动端 Web & H5）
- **核心一句话**：素材精致、配色协调却依然「像 AI 模板」时，差距往往在**视觉重心归位、用布局形态反差拉开主次、用局部裁切静默暗示可滑动、对齐基准线吸附，以及滑卡阈值回弹与列表进详情的连续空间接力**。

---

## 1. 核心设计原则

- **视觉重心唯一（Single Focal Anchor）**：一个展示型首屏只允许一个绝对主角；通过中轴网格对齐建立画面稳定感，并主动降低底部操作按钮的视觉体量，避免厚重通栏按钮抢走主视觉焦点。
- **形态反差建主次（Hierarchy via Layout Contrast）**：App 首页不要让所有内容区都使用同一种平铺卡片样式；主推区用「扇形/对称层叠」制造焦点，常规浏览区用「平铺列表」承接扫描效率，靠布局形态差异自然区分优先级。
- **控件外置稳操作（Decouple Controls from Motion Layer）**：卡片可以旋转、错位与横滑切换，但高频核心操作键（如封面播放键）必须抽离滑动层并锁定在稳定坐标，兼顾视觉变化与拇指肌肉记忆。
- **静默可供性与基准线收敛（Silent Affordance & Baseline Snap）**：横向列表不靠「左滑更多」文案或左右箭头提示，而是让边缘卡片自然截断露出一截；松手后借助温和滚动吸附自动对齐上方区块标题的左侧基准线，保证滑完依然工整。
- **手势双结果与空间不断裂（Threshold Gesture, Hero Continuity & Empty-State Loop）**：叠卡堆区分「未过阈值弹性回弹」与「过阈值划走并由后卡递补」两种手感；列表进详情让同一张图双向接力展开/收回；空清单绝不留死白页，提供直达发现页的单一入口并在跳回后错峰呈现内容。

> 保持同一套视觉与空间参数，不同技术栈按以下原生/标准原语映射，不写冗长 hack。

## 布局、手势与页面接力

### 01 中轴对齐与按钮降权（`Grid Alignment & CTA De-emphasis`）

**适用**　App 启动页、功能引导页（Onboarding）、创作/AI 工具欢迎页

主封面、主标题、副标题与底部按钮统一沿竖直中心轴对齐；把通栏厚重按钮收窄为紧凑胶囊（如 `358×64` → `168×48`），减少次要元素体量。

- `ctaCompactSize`　`168 × 48px` 居中胶囊（替代 `358 × 64px` 通栏重压按钮）　引导页/主视觉展示屏降低底部 CTA 视觉权重，把呼吸感与重心还给主封面

**01 中轴对齐 + 紧凑胶囊**
- **CSS / Mobile Web**　`align-items: center` + `min-width: 168px; height: 48px; border-radius: 9999px`
- **Flutter**　`Column(crossAxisAlignment: .center)` + 紧凑 `FilledButton`（`StadiumBorder`，勿填满 `double.infinity`）
- **React Native**　`alignItems: 'center'` + 居中胶囊 `Pressable`（`height: 48, borderRadius: 999`）
- **SwiftUI**　`VStack(alignment: .center)` + `.buttonBorderShape(.capsule)`（不加 `.frame(maxWidth: .infinity)`）

- **避免盲目缩小所有底部主按钮**：
  - **反例**：在登录提交页、结账支付页或高频单手表单确认页也把 CTA 缩成窄胶囊，牺牲点击热区与转化率。
  - **替代**：仅在**主视觉展示型页面**（启动页、引导页、作品封面预览）降权 CTA；强转化与表单提交页仍保留通栏或大热区按钮。

> 1. **网格对齐与降权（`Grid Alignment`）**：展示型首屏封面与标题沿中轴居中对齐，底部主按钮采用紧凑居中胶囊（约 `168×48`）而非通栏厚重按钮，把视觉重心留给主视觉；

### 02 扇形层叠与布局主次对比（`Fanned Card Stack & Layout Contrast`）

**适用**　多样式/多模版预览轮播、App 首页顶部精选推荐区 vs 下方常规流

**A. 轮播叠卡**：多张封面以中心锚点 `50% 50%` 扇形展开（前景 `-14°`，后层依次错开露边），**播放键等核心控件置于滑动层之外并固定位置**。<br>**B. 首页分区**：上方主推 3 张卡采用中正外倾（两侧各向外转 `14°`）的层叠布局，下方模板/内容区保留平铺网格。

- `stackOrigin`　`X 50% Y 50%`（中心锚点）　扇形叠卡围绕几何中心旋转，切换与错位时视觉重心不偏移
- `fanLeadAngle`　`-14°`（前景主卡逆时针偏转）　多封面轮播的主卡倾角，后层卡片依次错开露边，建立前后空间层次与横滑暗示
- `heroTriadAngles`　中卡 `0°` 居前，左右副卡各向外转 `-14°` / `+14°`　App 首页顶部三卡主推区的对称层叠构图，与下方平铺区拉开主次

**02 扇形层叠 + 外置固定控件**
- **CSS / Mobile Web**　外层 `position: relative`；卡片 `transform-origin: 50% 50%; rotate(-14deg)`；播放键作为同级兄弟节点绝对居中放在滑动层外
- **Flutter**　外层 `Stack(alignment: .center)`；卡片层用 `Transform.rotate(angle: -14 * pi / 180)` + 手势切卡；播放键作为 `Stack` 顶层独立子组件固定居中
- **React Native**　外层 `View`；卡片用 `transform: [{ rotate: '-14deg' }]` + `zIndex`；播放键绝对定位在滑动手势层之外
- **SwiftUI**　外层 `ZStack`；卡片用 `.rotationEffect(.degrees(-14), anchor: .center)` + `.zIndex`；播放键置为 `ZStack` 顶层固定居中视图

1. **`Fanned Card Stack`（本规范）vs `Stack Fan`（[popup-motion-system.md](popup-motion-system.md)）**：
   - **扇形层叠（`Fanned Card Stack`）**：用于**首屏主视觉轮播或首页顶部主推区**，卡片绕中心轴呈 `-14°` 或对称 `±14°` 露边叠放，强调第一眼焦点、横向滑动切换与外置固定控件；
   - **叠卡展开（`Stack Fan`）**：用于**多份报告、通知或专题卡的纵向彩条收纳**，默认竖直露标题叠放，点击后错帧向下扇开阅读、点「叠起」原路收回。

- **避免整页到处层叠与旋转**：
  - **反例**：首页从上到下每个模块都加 `14°` 旋转或卡片叠放，导致页面失衡、信息扫描效率崩塌。
  - **替代**：单屏最多只允许 **1 个** 主推区块采用层叠构图，其余区块严格用平铺网格或规则列表承接，靠「反差」而非「堆叠」建层次。

- **避免把交互按钮绑死在旋转/滑动卡片内**：
  - **反例**：播放按钮跟着封面旋转 `-14°` 并在左右滑动时跟着漂移，导致连续切换预览时点击落空。
  - **替代**：将播放键等核心交互控件抽离到滑动层外，保持水平垂直正放与固定坐标。

> 2. **扇形层叠与主次反差（`Fanned Card Stack`）**：多封面预览以中心锚点 `50% 50%` 扇形叠放（主卡 `-14°`，后层依次露边），播放键等核心按钮放在滑动层外保持固定不动；App 首页顶部主推区可用 3 卡对称层叠（两侧各向外转 `14°`），下方常规区保持平铺排列以拉开主次；

### 03 局部露出（`Partial Card Reveal`）

**适用**　App 首页横向模板列表、分类推荐流、合集/歌单横滑区块

横向排列卡片时故意打破整数倍满屏排布（例如卡宽 `32%`、间距 `3%`，呈 `2.x` 张），让最右侧卡片只露出 `20%–40%` 并被屏幕边缘自然裁切。

- `peekCardRatio`（2.x 张）　卡宽 `32%`（390px 屏约 `125px`），间距 `3%`　完整展示 2 张卡 + 第 3 张卡右缘截断露出，无箭头静默暗示可左滑
- `peekCardRatio`（1.x 大卡）　卡宽 `76%–82%`，间距 `12px–16px`　单主卡横向流通用拓展配比，确保下一张卡右缘露出自身宽度的 `20%–40%`

**03 局部露出（2.x / 1.x）**
- **CSS / Mobile Web**　`display: flex; overflow-x: auto; gap: 3%; padding-inline: 5.5cqw;`；子卡 `flex: 0 0 32%`
- **Flutter**　`ListView.separated(scrollDirection: .horizontal, padding: symmetric(horizontal: gutter))`；卡宽按屏宽 `0.32`（大卡可用 `PageController(viewportFraction: 0.8)`）
- **React Native**　`FlatList horizontal` + `contentContainerStyle={{ paddingHorizontal: gutter }}` + 子卡宽 `width * 0.32`
- **SwiftUI**　`ScrollView(.horizontal)` + `LazyHStack(spacing: 12)` + `.contentMargins(.horizontal, gutter, for: .scrollContent)` + 容器宽 `0.32`

- **避免整数倍塞满或只露一条细缝**：
  - **反例**：横向卡片刚好 3 张严丝合缝撑满屏宽（用户不知道能滑），或第 3 张只露出 `4px–8px` 边缘（看起来像切图溢出 Bug）。
  - **替代**：精确控制卡宽与间距，让边缘截断卡片稳定露出自身宽度的 **`20%–40%`**。

> 3. **局部露出（`Partial Card Reveal`）**：横向卡片列表按非整数倍配比（如卡宽 `32%`、间距 `3%`）排布，让第 3 张卡片右缘自然截断露出 `20%–40%`，不加箭头或提示文字即可暗示左滑；

**验收优先**　上面的 32% 卡宽、3% 间距是来源示例，在常见容器中第三张会露出过多。实际以第三张自身宽度的 20%–40% 可见为准。设首卡左沿到裁切边为 A，间距为 g，目标露出比例为 p，卡宽取 `(A - 2g) / (2 + p)`。例如查询容器与视口同宽、左右内边距各 5.5cqw、gap 为内容宽度的 3%，目标 30% 时用 `flex: 0 0 calc((100% + 5.5cqw - 6%) / 2.3)`。换容器后复测首屏和吸附停靠。

### 04 对齐基准线的滚动吸附（`Baseline-Aligned Scroll Snap`）

**适用**　所有配合「局部露出」使用的横向卡片列表与精选横滑区

横向容器开启 `scroll-snap-type: x proximity`，子卡设 `scroll-snap-align: start`，容器 `scroll-padding-left` 严格等于区块标题左内边距（如 `5.5cqw`），松手自动对齐左沿。

- `snapType`　`scroll-snap-type: x proximity`　温和吸附：允许快速惯性扫读，松手靠近对齐点时自然停靠，避免强制锁死发粘
- `snapAlign`　`scroll-snap-align: start`　每张卡片以左侧边缘作为停靠基准
- `snapPaddingLeft`　`5.5cqw`（或全局水平边距 `var(--page-gutter)`，约 `20px–22px`）　让每次滑动停靠后的首卡左沿，与上方区块标题左侧对齐线严格重合

**04 左沿基准线吸附**
- **CSS / Mobile Web**　容器 `scroll-snap-type: x proximity; scroll-padding-left: 5.5cqw;`；子卡 `scroll-snap-align: start;`
- **Flutter**　自定义按 `itemWidth + gap` 与左 `gutter` 对齐的温和 `ScrollPhysics`（避免强锁整页的 `PageScrollPhysics` 破坏快速扫读）
- **React Native**　`FlatList` 配 `snapToInterval={cardWidth + gap}`、`snapToAlignment="start"`、`decelerationRate="fast"` + 左 `paddingLeft: gutter`
- **SwiftUI**　`LazyHStack` 配 `.scrollTargetLayout()` + `ScrollView` 加 `.scrollTargetBehavior(.viewAligned)` + `.contentMargins(.leading, gutter, for: .scrollContent)`

2. **`Baseline-Aligned Scroll Snap`（本规范）vs `Snap First, Then Draw`（[popup-motion-system.md](popup-motion-system.md)）**：
   - **左沿基准线吸附**：采用 `proximity` 温和吸附对齐标题左基准线，服务于**横向推荐卡片流**的顺滑浏览与整齐收尾；
   - **吸附卡加画线**：要求松手彻底停稳后再逐段绘制侧边时间线，仅适用于**关键事件复盘/步骤时间轴**。

- **避免常规推荐流强用 `mandatory` 吸附**：
  - **反例**：长横向列表强制 `scroll-snap-type: x mandatory`，用户想快速扫读时每划一下就被生硬拽停。
  - **替代**：推荐流默认使用 `x proximity` 温和吸附；仅强分页轮播（如商品主图、全屏引导页）使用 `mandatory`。

> 4. **对齐标题线的滚动吸附（`Scroll Snap`）**：横向容器使用 `scroll-snap-type: x proximity`、卡片设 `scroll-snap-align: start`，并设置与上方区块标题左内边距一致的 `scroll-padding-left`（如 `5.5cqw`），确保每次滑动松手后左沿严丝合缝对齐标题基准线；

### 05 阈值滑卡堆与递补（`Swipe Deck Threshold & Spring-Back`）

**适用**　灵感/目的地探索卡堆、每日推荐筛选、轻量卡片式决策流

叠放卡堆提供双结果手感：**短距离拖动未过阈值松手，弹性回弹归原位**；**滑过阈值则移走顶卡，后层卡片依次前移放大补位**，且关联的剩余数量计数器同步递减。

- `swipeDeckThreshold`　水平拖出 `< 30%–35%` 卡宽松手回弹原位；`≥ 阈值` 或高速轻扫移走顶卡　明确区分「犹豫试探（回弹）」与「果断滑走（后卡递补 + 剩余数同步递减）」两种结果

**05 阈值滑卡堆与递补**
- **CSS / Mobile Web**　Pointer/Framer Motion `drag="x"`：`abs(offset) < threshold` 弹簧回 `0`，越过阈值飞出并 `pop` 顶卡，后卡用 `scale/translateY` 递补并同步更新剩余数
- **Flutter**　`GestureDetector(onHorizontalDragUpdate/End)` + `SpringSimulation` 回弹或移出顶卡，`Stack` 后卡按索引插值上浮补位并同步计数
- **React Native**　`Gesture.Pan()` + Reanimated `withSpring(0)` 回弹或 `withTiming(±screenWidth)` 移出顶卡，后卡插值缩放递补
- **SwiftUI**　`DragGesture` 判阈值回弹或移出顶卡，后层卡片随拖拽进度插值 `scaleEffect / offset` 递补

- **避免滑卡堆过于敏感或缺少无手势兜底**：
  - **反例**：轻轻一碰就划走卡片无法反悔，或者只能靠左滑操作导致辅助用户/单手不便。
  - **替代**：设置清晰拖拽阈值（`< 30%–35%` 必弹性回弹原位），并保留底部显式跳过/下一张操作按钮或撤回能力。

> 5. **阈值滑卡堆与递补（`Swipe Deck`）**：叠放推荐卡堆短距离拖动松手弹性回弹原位；划过阈值则移走顶卡，后层卡片依次前移补位且剩余数量同步递减；

**来源分歧**　原参数表允许高速轻扫例外，反例要求距离不足必回弹。普通拖动按距离判断。对短而快的轻扫，保持项目已有规则，未定义时先确认是否允许速度例外，勿擅自设定速度阈值。

### 06 列表↔详情大图双向接力（`List-to-Detail Container Transform`）

**适用**　旅行/内容/商品/菜谱等所有从图文卡片流进入详情页的高频路径

点击列表卡片图片时，**列表小图原地连续展开成详情页顶部大图**，详情标题与正文随后错峰淡入；**点击返回时同一张大图反向平滑收回列表原位**（配合「空状态直达入口 → 跳回发现页内容错峰进入」构成完整浏览闭环）。

- `heroDetailTiming`　图片容器接力展开约 `320–400ms`；详情文字晚 `80–120ms` 错峰进入；返回反向收回原位　列表页与详情页靠同一主图连成连续空间，避免硬切白屏与图字混撞

**06 列表↔详情大图接力**
- **CSS / Mobile Web**　Framer Motion `layoutId` 或 `View Transitions API` 接力图片容器矩形与圆角，详情文字延迟 `80–120ms` 淡入；返回自动逆播收回
- **Flutter**　`Hero(tag: item.id)` 或 Material `OpenContainer` 双向接力图片容器，详情正文通过 `FadeTransition + Interval` 延后进入
- **React Native**　Reanimated `sharedTransitionTag`（或测量 `measureInWindow` 浮层插值）双向接力主图，正文延迟淡入
- **SwiftUI**　`.matchedGeometryEffect(id: item.id, in: ns)`（或 iOS 18 `.navigationTransition(.zoom(sourceID:in:))`）双向展开收回

- **避免列表进详情只做单向展开、返回却生硬闪退**：
  - **反例**：点进详情页图片丝滑放大，点返回时整页突然硬切回列表，空间连接瞬间断裂。
  - **替代**：使用共享元素双向接力，返回时同一张主图反向收回列表原坐标；同时空清单页面必须给明确行动入口跳回发现页，拒绝死胡同空页面。

> 6. **列表↔详情大图接力与空态闭环（`Hero Detail & Empty Guide`）**：点击列表卡片图片时，小图原地连续展开成详情页大图，详情文字随后错峰进入，返回时同一张大图平滑收回列表原位；当行程/清单为空时显示清晰空状态与直达发现页入口，跳回后内容依次错峰进入。

## 工程、无障碍与回归

- **性能**：卡片旋转、层级错位与切换动效只操作 GPU 合成属性（`transform`、`opacity`），禁止在滚动/拖拽回调中修改布局尺寸；横向滑动容器独立裁剪溢出，防止带动整页横向晃动。
- **触控与无障碍**：
  - 紧凑胶囊按钮与外置固定播放键的可点击热区均需满足 `≥ 44 × 44pt`（Android `≥ 48 × 48dp`）；
  - 当系统开启减少动效（`prefers-reduced-motion: reduce` / Flutter `MediaQuery.maybeDisableAnimationsOf(context)`）时，保留静态层叠构图与局部露出比例，切卡与吸附切换为柔和淡切或直接定位，不做弹性摆动；
  - 扇形轮播需支持无障碍语义标签与非手势切换兜底（如点击边缘露出的后层卡片亦可切卡）。
- **回归检查项**：
  1. 引导页/展示页的封面、标题与按钮是否沿中轴对齐，底部按钮未抢走封面视觉重心？
  2. 扇形叠卡轮播的播放/主操作按钮是否位于滑动层外并在切卡时位置不动？
  3. 横向卡片列表最右侧卡片是否稳定露出 `20%–40%`（无额外箭头或「左滑」提示文字）？
  4. 横滑松手停稳后，首张可见卡片左沿是否与上方区块标题左侧对齐线严格重合？
