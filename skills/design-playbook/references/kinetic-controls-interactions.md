# 苹果式精密与拟物控件交互规范（Kinetic & Tactile Controls）

- **来源 / 灵感**：《AI 做出苹果式的审美交互，关键在这 8 个细节》+《UI 设计 Skill：教你实现苹果式拟物设计》（西瓜同学精密控件与硬件拟物交互合集）
- **适用端**：跨端通用（Web / React / Flutter / React Native / SwiftUI）；其中 **8 项 App 与 Web 通用**，**2 项桌面/键鼠主力（含移动端降级策略）**
- **核心一句话**：让控件从「能用」跃升到「一上手就有苹果式高级质感」，靠的不是堆砌花哨动画，而是**符合触屏直觉的手势映射、带滞回死区的物理轨迹、写全逆向态的状态机、填充与描边的双状态正交表达，以及多入口共用同一数据源的工程统一感**。

---

## 1. 核心设计原则（三大底层心法）

- **写死物理阈值，不写模糊形容词（Explicit Physics Thresholds）**：向 AI 描述微交互时，必须给出具体边界与耦合关系（如吸附与脱离死区 `±2.2`、拉伸倍率随跨越格数 `1.22× → 1.42×`、单次翻页 `340ms`），而非空泛要求「丝滑/高级」。
- **拆全状态机，尤其写清逆向与中途取消态（Complete State Machines）**：长按必须拆分「按下 / 持续 / 提前松手取消 / 完成」四态；点赞必须区分 `+1 上滚` 与 `-1 下滚`；翻卡必须把「悬停微倾」与「点击翻面」彻底解耦，避免误触发与状态打架。
- **多控件组合：先统一容器 Token，再强约束单数据源（Single Source of Truth）**：多个交互控件并排组合时，先锁定共享卡片底色、圆角（如 `24px`）、内边距（`20px`）与间距（`16px`）且展开互不挤压；再让所有触发入口（如命令搜索栏与面板预设按钮）共用同一组状态数据与同一 `340ms` 过渡曲线，确保不同入口触发的动画轨迹完全重合。

| Token / 维度 | 推荐值 | 用途与体感说明 |
|---|---|---|
| `widgetCardSpec` | 统一卡片圆角 `24px`、内边距 `20px`、卡间距 `16px` | 多控件并排组合时的视觉统一基线，浮层展开不挤动邻卡 |

## 精密与拟物控件

### 01 拟物旋钮（垂直手势 + 滞回吸附）（`Vertical-Drag Rotary Dial & Detent`）

App / 移动端 ✅ 强烈推荐　·　Web / 桌面端 ✅ 强烈推荐

**圆弧刻度、直线上下拖动**（不绕圈遮挡刻度，按下零跳变，上拖顺时针/下拖逆时针，刻度逐格点亮、中心数字恒 `0°` 水平）；阻尼 `0.65`，离目标刻度 `< 2.2` 吸住、原始拖出 `≥ 2.2` 脱离。

- `knobGain` / `detentBand`　垂直拖动原值增速 `0.65`（按下零跳变，中心读数恒 `0°` 水平）；吸附 `< 2.2`，原始拖出 `≥ 2.2` 脱离　圆弧刻度配直线上下拖动不遮挡刻度；靠近关键刻度自动对齐、微抖不漂移、继续拖干脆脱离

**01 旋钮垂直手势 + 滞回吸附**
- **CSS / Web (React)**　Pointer Capture 读取 `deltaY`（按下零跳变）维护 `rawValue` 与 `snappedValue` 双状态：进 `< 2.2` 锁目标，`abs(raw - snap) >= 2.2` 解锁；外圈刻度逐格点亮，数字容器不旋转
- **Flutter**　`GestureDetector(onVerticalDragUpdate)` 维护相对 `deltaY` 与滞回死区 + 吸附触发 `selectionClick()`，指针旋转而中心 `Text` 保持 `0°` 水平
- **React Native**　`Gesture.Pan()` 读取 `translationY` + Reanimated `useSharedValue` 双状态滞回 + 触觉 tick，中心数字不随旋钮旋转
- **SwiftUI**　`DragGesture` 读取 `translation.height` 维护 `rawValue` 滞回状态 + `.sensoryFeedback(.selection)`，中心 `Text` 独立不旋转

1. **与 [web-interactions.md](web-interactions.md) 边界**：
   - `01 旋钮磁性吸附` 补齐了 `07 分档拖动条` 之外的**旋转连续调参 + 滞回死区（`±2.2`）**场景。

- **避免旋钮吸附只有进入阈值没有脱离死区**：
  - **反例**：离开刻度 `0.1` 就立刻跳出，导致手指稍微一抬读数在 `74 ↔ 75` 间疯狂抽搐。
  - **替代**：必须用原始拖出距离维护对称滞回区间（如 `< 2.2` 吸住、`≥ 2.2` 才脱离）。

- **避免在触屏上强迫用户绕圆圈拖旋钮或让中心数字跟着歪斜**：
  - **反例**：手指按在旋钮上画圆时完全遮挡外圈刻度，按下瞬间数值还跳到手指落点，且中间数字随指针转成斜字难以阅读。
  - **替代**：采用「圆弧刻度 + 垂直上下拖动」，按下零跳变，中心读数严格保持 `0°` 水平。

- **01 拟物旋钮（垂直手势 + 滞回吸附）**：
  > 采用垂直上下拖动控制圆弧旋钮（不绕圈遮挡刻度）：手指按下时保持当前数值零跳变，上拖顺时针、下拖逆时针，外圈刻度逐格点亮，中心读数实时更新但始终保持 `0°` 水平；拖动原值增速 `0.65`，离目标预设刻度 `< 2.2` 时指针与读数自动吸住对齐，按原始拖出距离达到 `2.2` 才脱离吸附。

### 02 弹性拉伸标签（`Elastic Pill Switcher`）

App / 移动端 ✅ 强烈推荐　·　Web / 桌面端 ✅ 强烈推荐

`Spring 280/26`（`380ms`）；只拉伸背景滑块（邻格 `1.22×`、跨两格+ `1.42×`），文字与图标留在原位。

- `elasticPillSpring`　`Spring(stiffness: 280, damping: 26)`，约 `380ms`，纯 GPU `transform`　分段标签滑块曲线，保证零重排与利落回弹
- `elasticStretchScale`　切相邻 `1` 格拉长 `1.22×`；跨 `2` 格及以上拉长 `1.42×`；到位回 `1.00×`　拉伸幅度与移动距离耦合，**图标和文字锁死原位**，只拉伸背景胶囊

**02 距离耦合弹性标签**
- **CSS / Web (React)**　Framer Motion `spring(stiffness: 280, damping: 26)` 或 FLIP 计算 `deltaIndex` 映射 `scaleX(1.22 / 1.42)`，文字独立上层
- **Flutter**　`SpringSimulation(stiffness: 280, damping: 26)` 驱动底块 `Transform.scale(scaleX: ...)`，文字层置于 `Stack` 上层不动
- **React Native**　Reanimated `withSpring` 驱动滑块 `translateX` 与峰值 `scaleX`（随跨格数插值），文字独立渲染
- **SwiftUI**　`.matchedGeometryEffect` 配 `.spring(response: 0.38, dampingFraction: 0.78)` 叠加距离耦合水平拉伸，文字独立层级

1. **与 [web-interactions.md](web-interactions.md) 边界**：
   - `02 弹性拉伸标签` 是 `web-interactions.md` 中 `05 导航悬停指示块` 的**物理高阶版**：增加「按跨越格数动态拉伸 `1.22× / 1.42×` + `Spring 280/26` + 文字原位锁死」约束，同时适用于 App 分段控件与 Web Tab；

- **02 距离耦合弹性标签**：
  > 切换分段标签时仅拉伸背景滑块，图标和文字始终留在原位不动；使用 `Spring 280/26`（约 `380ms`，纯 GPU `transform`）：切相邻 1 格时滑块拉长至原宽 `1.22×`，跨 2 格及以上拉长至 `1.42×`，到位后弹性收回 `1.00×`。

### 03 四态长按确认（`Hold to Confirm`）

App / 移动端 ✅ 强烈推荐　·　Web / 桌面端 ✅ 推荐

按下缩 `95%` → 持续 `1.15s` 同步推进度环与百分比 → 提前松手归零 → 按满出对勾保结果。

- `holdConfirmSpec`　按下缩至 `95%`；满圈时长 `1.15s`；提前松手平滑归零　高危操作免弹窗防误触，提供可逆的安全缓冲窗口

**03 四态长按确认**
- **CSS / Web (React)**　`pointerdown/up/leave/cancel` 驱动 `scale(0.95)` + SVG `stroke-dashoffset`（`1.15s`）+ 取消时反向回退
- **Flutter**　`Listener` (`onPointerDown/Up/Cancel`) + `AnimationController(1150ms)` 正向推进与 `reverse()` 回退 + `CustomPaint` 进度环
- **React Native**　`Gesture.LongPress` / `onPressIn/Out` + Reanimated `withTiming(1, { duration: 1150 })` 与取消回零
- **SwiftUI**　`DragGesture(minimumDistance: 0)` 或 `.onLongPressGesture(minimumDuration: 1.15)` 驱动 `.trim(from: 0, to: progress)`

2. **与 [popup-motion-system.md](popup-motion-system.md) 边界**：
   - `03 四态长按确认` 适用于**高危操作防误触（不弹窗直接原地长按）**，区别于 `Done Burst`（普通高价值确认点击后的情绪迸发）。

- **避免给高频普通按钮套长按确认**：
  - **反例**：收藏、保存草稿、切换筛选项也要求按住 `1.15s`，操作效率灾难性下降。
  - **替代**：`Hold to Confirm` 仅用于**不可逆或高成本操作**（上线部署、删除账号、清空数据、紧急停止）。

- **03 四态长按确认**：
  > 把按下、持续、取消、完成 4 种状态分开实现：按下立即缩至 `95%`；持续按住 `1.15s` 期间外圈进度环与中心百分比同步推进；未满 `1.15s` 提前松手则回弹且进度平滑归零；按满 `1.15s` 后展示对勾完成态并保留结果。

### 04 双向滚动点赞计数（`Elastic Like Counter`）

App / 移动端 ✅ 强烈推荐　·　Web / 桌面端 ✅ 强烈推荐

图标 `450ms` 压扁弹起填色；数字 `280ms` 滚动——`+1` 从下往上滚入，`-1` 从上往下滚入。

- `likeFeedbackTiming`　图标压弹填色 `450ms`；数字双向滚动 `280ms`（`+1` 上滚 / `-1` 下滚）　图标表达选中状态，数字滚动方向直接传达增减语义

**04 双向滚动计数**
- **CSS / Web (React)**　图标关键帧 `450ms`；数字位 `overflow: hidden`，根据 `delta > 0` 切换 `translateY(100%→0)` 或 `(-100%→0)`（`280ms`）
- **Flutter**　`AnimatedSwitcher` 配合动态 `SlideTransition`（按增减符号切 `Offset(0, ±1)`，`280ms`）+ 图标 `ScaleTransition`
- **React Native**　Reanimated 按方向切换 `entering/exiting` `translateY`（`280ms`）+ 图标 `withSequence` 压弹
- **SwiftUI**　`.contentTransition(.numericText(countsDown: delta < 0))` + 图标 `.symbolEffect(.bounce)`

2. **与 [popup-motion-system.md](popup-motion-system.md) 边界**：
   - `04 双向滚动点赞计数` 细化了 `Linked State` 的**语义方向（`+1` 上滚 / `-1` 下滚）与精确时长（图标 `450ms`、数字 `280ms`）**；

- **04 双向滚动点赞计数**：
  > 一次点击同步驱动两处反馈：图标 `450ms` 先压扁再弹性弹出并填红（取消恢复空心）；数字 `280ms` 滚动——数量 `+1` 时新数字从下方往上滚入，`-1` 时旧数字从上方往下滚入。

### 05 逐位对比翻页计数（`Split-Flap Diff Digits`）

App / 移动端 ✅ 强烈推荐　·　Web / 桌面端 ✅ 强烈推荐

逐位比较新旧数字，只翻发生变化的数位（如 `049→050` 翻两位，百位不动），单次 `340ms`。

- `splitFlapDuration`　单数位翻转 `340ms`（逐位 Diff，仅翻变化位）　`042→043` 只翻个位，`049→050` 同时翻十位与个位，进位清晰不杂乱

**05 逐位翻页计数**
- **CSS / Web (React)**　将新旧值补零拆字符数组，仅 `prev[i] !== next[i]` 的槽位挂载 `rotateX` 翻牌动画（`340ms`）
- **Flutter**　按字符索引比对，仅变化位触发局部 `AnimationController(340ms)` 绕 X 轴上下半页翻折
- **React Native**　按索引 Diff 仅对变位子组件触发 `rotateX` 翻折动画（`340ms`）
- **SwiftUI**　`ForEach` 按位比较字符，仅变化位执行 `rotation3DEffect(.degrees(...), axis: (x: 1, y: 0, z: 0))`

- **避免翻页计数每次变化都全数位一起翻**：
  - **反例**：`042 → 043` 时连百位 `0` 和十位 `4` 也跟着白白翻一遍，视觉噪点极大。
  - **替代**：严格逐位 Diff，只翻真正改变的数位，且数字必须使用等宽数字（`tabular-nums`）。

- **05 逐位对比翻页计数**：
  > 每次数值变更时逐位比较新旧数字，只翻转发生变化的数位（如 `042→043` 只翻个位，`049→050` 同时翻十位和个位，未变数位静止），单次翻页时长 `340ms`，启用等宽数字避免抖动。

### 06 3D 悬停高光 + 点击翻卡（`Holographic Tilt & Flip`）

App / 移动端 ⚠️ 降级（去悬停，留点击翻面/陀螺仪）　·　Web / 桌面端 ✅ 强烈推荐

悬停只改倾角与全息高光；点击才 `620ms` 绕中轴翻 `180°`；移开只复原倾角，**保留正反面**。

- `tiltFlipSpec`　悬停微倾约 `±6°–8°` + 全息高光随光标；点击 `Y` 轴 `180°` 翻面 `620ms`　悬停只倾不翻、移开只归零倾角并**保留当前正反面**

**06 悬停高光 + 点击翻卡**
- **CSS / Web (React)**　`pointermove` 仅更新 `rotateX/Y` 与 `--glare-x/y`；`click` 切换 `flipped` 状态驱动 `rotateY(180deg)`（`620ms`）
- **Flutter**　桌面/Web 用 `MouseRegion` 控倾角与高光，点击用独立 `AnimationController(620ms)` 绕 Y 轴翻面（移动端仅保留点击翻面）
- **React Native**　移动端保留 `620ms` 点击 `rotateY` 翻面（可选陀螺仪微倾）；Web 端补 `onPointerMove` 倾角
- **SwiftUI**　点击驱动 `.rotation3DEffect(.degrees(flipped ? 180 : 0), axis: (0, 1, 0))`（`0.62s`）；桌面端叠加 `.onContinuousHover`

2. **与 [popup-motion-system.md](popup-motion-system.md) 边界**：
   - `06 3D 悬停高光 + 点击翻卡` 补全了 `Flip to Reveal` 在桌面端的**悬停微倾高光 + 移开保留正反面**解耦规则；

- **避免 3D 卡片悬停就自动翻面**：
  - **反例**：鼠标刚滑过想看正面信息，卡片突然翻到背面；鼠标移出卡片又强行翻回正面。
  - **替代**：严格分离职责——悬停只做微倾与高光，点击才 `180°` 翻面，移出只归零倾角、保留当前面。

- **06 悬停高光与点击翻卡解耦**：
  > 把悬停与点击彻底分开：悬停时仅根据光标位置微调 3D 倾角（`±6°–8°`）与动态全息高光；点击后才绕竖直中轴 `180°` 翻面（`620ms`）；鼠标移开时只平滑复原倾角与高光，保留当前正/反面状态。

### 07 原地锚定命令搜索（`Morphing Command Palette`）

App / 移动端 ⚠️ 降级（底部触发展开层）　·　Web / 桌面端 ✅ 强烈推荐

列表向下展开、边输边筛、回车执行后清空收起并在下方短暂提示结果，**输入框全程固定原地**。

**07 原地锚定命令栏**
- **CSS / Web (React)**　顶部输入行固定高度与坐标，结果面板在下方 `grid-template-rows: 0fr→1fr` 展开且不推动上方定位
- **Flutter**　固定顶部输入框区域，下方用 `AnimatedSize` 展开命令列表，回车清空并渲染短暂 `StatusBanner`
- **React Native**　固定顶部 `TextInput` 锚点，下方用 Reanimated `Layout` 展开/收起列表，执行后淡入结果提示条
- **SwiftUI**　`VStack(alignment: .leading)` 顶部固定 `TextField`，下方条件渲染列表加 `.transition(.opacity.combined(with: .move(edge: .top)))`

- **避免命令栏展开时顶飞输入框或挤垮邻近卡片**：
  - **反例**：点开搜索框后输入框突然居中跳变，或者把右侧面板挤到下一行。
  - **替代**：输入框坐标全程锚定不动，命令列表向下平滑展开并保持邻近卡片稳态。

- **07 原地锚定命令搜索**：
  > 输入行坐标全程固定不动：聚焦时命令列表向下平滑展开，边输入边实时筛选；按回车执行当前命令，清空输入并收起列表，在输入框下方短暂展示一行轻量执行结果提示。

### 08 曲线联动与多控件同源（`Single-Source EQ & Sync`）

App / 移动端 ✅ 强烈推荐　·　Web / 桌面端 ✅ 强烈推荐

同一数组驱动多推子与贝塞尔曲线（切预设 `340ms` 同步，手调取消预设高亮）；跨控件入口共用同源状态与过渡。

- `eqSyncDuration`　预设切换同步过渡 `340ms`（5 维数组同源驱动推子与曲线）　推子与曲线严丝合缝同步；手调任一推子立刻取消预设高亮

**08 曲线与多控件同源**
- **CSS / Web (React)**　单一 `bands` 状态源（如 Zustand / Context），命令栏与面板调用同一 `applyPreset(id)`，以 `340ms` `requestAnimationFrame` 插值 SVG 三次贝塞尔路径与推子
- **Flutter**　`ValueNotifier<List<double>>` / Riverpod 共享预设数组，`TweenAnimationBuilder(340ms)` 同步驱动 `CustomPaint` 曲线与滑杆
- **React Native**　共享 Reanimated `SharedValue` 数组，命令栏与面板调用同一 `withTiming(340ms)` 目标预设更新
- **SwiftUI**　`@Observable` 共享频段数组，两入口调用同一 `withAnimation(.easeInOut(duration: 0.34))` 更新 `Path` 与滑杆

- **08 曲线联动与多控件同源**：
  > 统一并排卡片的深色底、圆角 `24px`、内边距 `20px` 与间距 `16px`，展开列表不挤动右侧均衡器；5 根推子与贝塞尔曲线由同一组 5 维数据驱动，切预设 `340ms` 同步过渡，手调单根立即取消预设高亮；命令栏执行预设与均衡器点击预设共用同一套预设切换函数，从同一预设出发两入口走完全一致的 `340ms` 运动轨迹。

### 09 机械按键组（光影下沉 + LED 锁定）（`Tactile Keycap & LED Latching`）

App / 移动端 ✅ 强烈推荐　·　Web / 桌面端 ✅ 强烈推荐

单选互斥键不靠夸张缩放弹跳：选中时**键帽下沉 + 底部投影收窄 + 上方指示灯亮起**，原选中键同时抬起、投影复原并熄灯；松手后保持锁定态。

- `tactileKeycapState`　选中键帽轻微下沉 + 底部投影收窄 + LED 指示灯亮起（互斥抬起/熄灯）　不靠夸张缩放回弹，仅凭细微高度、光影与灯光建立实体硬件按键锁定感

**09 机械按键下沉 + LED**
- **CSS / Web (React)**　选中态 `translateY(1.5px)` + 收窄 `box-shadow` + 内部 LED 节点亮色与微弱外发光（`transition: 160ms ease-out`），禁用夸张 `scale`
- **Flutter**　`AnimatedContainer(duration: 160ms)` 同步切换 `Matrix4.translationValues(0, 1.5, 0)`、收窄 `BoxShadow` 与顶部 LED 发光胶囊
- **React Native**　`Animated` / Reanimated 同步驱动 `translateY: 1.5`、`shadowRadius` 收窄与顶部 LED 透明度/发光
- **SwiftUI**　`.offset(y: isSelected ? 1.5 : 0)` + `.shadow(radius: isSelected ? 2 : 8)` + 顶部 LED 胶囊高亮

- **避免机械拟物键靠夸张弹跳缩放冒充实体感**：
  - **反例**：点击硬件通道按键时按钮放大缩回像果冻，松手后又看不出当前按下了哪个通道。
  - **替代**：仅通过键帽轻微下沉、底部投影收窄与常亮 LED 指示灯组合表达锁定态。

- **09 机械按键组物理反馈**：
  > 单选互斥硬件按键不做夸张缩放回弹；点击切换通道时，新选中键帽轻微下沉、底部阴影同步收窄、上方 LED 指示灯亮起，原选中键同时抬起恢复高度、复原底影并熄灯，松手后保持选中态。

### 10 双独立状态正交矩阵（`Orthogonal Dual-State Matrix`）

App / 移动端 ✅ 强烈推荐　·　Web / 桌面端 ✅ 强烈推荐

同一格子分开记录「用户选中」与「播放头/当前焦点」：已选中深色填充；经过已选中格整格亮强调色；经过未选中格**仅亮强调色描边**；移开恢复原态（可迁移至日历/表格游标/任务队列）。

- `dualStateMatrix`　选中态 = 深色填充；游标/播放头经过选中格 = 强调色填充；经过空格 = 仅强调色描边　用「填充（Fill）」与「描边（Stroke）」正交组合，在同一格子清晰表达两种独立状态

**10 双状态正交矩阵**
- **CSS / Web (React)**　分开维护 `selectedSet` 与 `activeIndex`；4 种组合样式直接映射：`!sel && !act` 浅底、`sel && !act` 深填充、`sel && act` 强调填充、`!sel && act` 浅底 + 强调 `outline/border`
- **Flutter**　分开维护 `Set<int> selected` 与 `int? playhead`；格子 `AnimatedContainer` 按 `2×2` 状态矩阵映射 `color` 与 `Border.all`
- **React Native**　独立 `selected` 与 `activeIndex` 状态，渲染层严格分离 `backgroundColor`（填充）与 `borderColor`（描边）
- **SwiftUI**　`@State var selected: Set<Int>` 与 `var activeIndex: Int?`，通过 `.fill(...)` 与 `.strokeBorder(...)` 正交组合

- **避免把两种独立状态混成同一种高亮色**：
  - **反例**：音序器、日历或任务矩阵里，用户已选状态和当前播放/游标位置都用同一种实心色块，扫过空格时让人误以为被选中了。
  - **替代**：严格用「填充（Fill）」与「描边（Stroke）」正交组合区分，扫过空格仅亮描边、移开即恢复。

- **10 双独立状态正交矩阵**：
  > 分开记录「用户选中集合」与「当前播放/焦点位置」两种独立状态：未选中格子为浅底，已选中格子用深色填充；焦点经过已选中格时整格亮起强调色填充，经过未选中格时仅点亮强调色描边，离开后各自恢复原视觉状态。

## 工程、触觉与无障碍护栏

1. **触觉反馈分层（App 移动端）**：
   - 旋钮吸住关键刻度、弹性标签切格、翻页进位：`selectionClick` / 轻量 tick；
   - 长按 `1.15s` 确认完成、点赞触发：`mediumImpact` / `lightImpact`。
2. **键盘与无障碍兜底**：
   - 旋钮与均衡器推子需支持键盘上下/左右键步进调节与 `aria-valuenow` 播报；
   - 长按确认需支持键盘按住 `Space / Enter` 满 `1.15s` 触发（并在无障碍设置下允许切换为「二次确认弹窗」替代长按）；
   - 命令搜索栏支持 `⌘K / Ctrl+K` 聚焦、`↑ / ↓` 选择、`Enter` 执行、`Esc` 收起。
3. **减少动效降级（Reduced Motion）**：
   - 在 `prefers-reduced-motion: reduce` / 系统减弱动画模式下：弹性标签取消拉伸改为柔和位移/淡切，3D 翻卡取消悬停倾角并将翻面改为 `180ms` 淡切，翻页计数改为直接更新数字，保留全部状态语义与单数据源联动。
