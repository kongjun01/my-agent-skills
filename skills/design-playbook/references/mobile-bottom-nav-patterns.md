# 移动端 App 与小程序底部导航规范（Mobile Floating Bottom Nav）

- **来源 / 灵感**：《5 种高级审美 App 和小程序底部导航设计》（西瓜同学移动端底栏拆解）
- **适用端**：移动端 App 与小程序（iOS / Android / Flutter / React Native / SwiftUI / 微信小程序 / H5）
- **核心一句话**：高级底部导航不只是换个配色皮肤，而是通过**胶囊分组、中央主操作分层、顶部细线或折叠工具托盘**建立清晰的操作心智，并在工程上严格做到**路由态、弹层态、角标态三者解耦 + 底部安全区避让**。

---

## 1. 核心设计原则

- **布局结构匹配产品心智（Structure Over Skin）**：单一高频发布动作给中央放大 `+`；核心业务与消息/个人中心要降噪隔离就拆左右双胶囊；入口超 5 个就收进右侧六点折叠托盘；信息密集浅色工具用顶部细线减重。
- **三大状态严格解耦（Decouple Route, Overlay & Badge）**：
  - `activeTab`（当前路由页签）：全局唯一，哪怕左右物理拆分两组也共用同一份选中态；
  - `overlayState`（中央 `+` 弹层、右侧六点工具托盘）：独立开关，展开或收起绝不篡改当前路由；
  - `badgeCounts`（红点/数字角标）：独立管理，切页时保持计数状态不被意外重置。
- **异形入口统一单选语义（Unified Selection Across Shapes）**：左侧「图标+文字」用高亮色表达选中，右侧「圆形头像」用白色外环（Focus Ring）表达选中；表现形态不同，但共享同一套互斥单选逻辑。
- **悬浮必留安全区与滚动避让（Safe Area & Scroll Clearance）**：所有悬浮胶囊底栏必须预留系统底部安全区（iOS Home Indicator / 小程序底部安全区），且页面主内容区底部必须加足留白防止遮挡末项内容。

| Token / 维度 | 推荐值 | 用途与体感说明 |
|---|---|---|
| `floatingPillRadius` | `9999px`（全圆角胶囊）或 `28px–32px`，底距安全区 `12px–16px` | 与屏幕边缘形成呼吸留白，摆脱传统贴底通栏的沉重感 |
| `safeAreaBottom` | 叠加 `env(safe-area-inset-bottom)` / `SafeArea` / 小程序 `safeArea` | 避免与系统底部手势条冲突，同时主滚动容器预留 `bottom-bar + 24px` 底部内边距 |

| 模式 / 要素 | CSS / Mobile Web | 微信小程序 | Flutter | React Native | SwiftUI |
|---|---|---|---|---|---|
| **悬浮底栏 + 安全区** | `position: fixed; bottom: calc(12px + env(safe-area-inset-bottom)); border-radius: 9999px;` | `custom-tab-bar` + `padding-bottom: calc(12px + env(safe-area-inset-bottom))` | `SafeArea(minimum: EdgeInsets.only(bottom: 12))` 包裹悬浮 `ClipRRect(borderRadius: 999)` | `useSafeAreaInsets().bottom + 12` 绝对悬浮定位 + `borderRadius: 999` | `.safeAreaInset(edge: .bottom)` 放置居中悬浮胶囊视图 |

## 底部导航模式

### 01 极简深色五等分（`Minimal Dark Pill + Independent Badge`）

**适用**　票务、内容社区、电商、消息高频 App / 小程序

深黑圆角胶囊 + 5 等分槽位 + 图标文字上下排；仅用纯白/灰对比区分选中态，关键入口右上角放红色数字角标；**图标与文字共用选中态，数字角标单独管理**。

**01 独立角标管理**
- **CSS / Mobile Web**　`activeTab` 与 `badges` 分状态存储；角标绝对定位在图标右上角不随选中重置
- **微信小程序**　`tabBar` 维护独立 `badges` data 字段，切页仅更新 `selected`
- **Flutter**　独立 `Badge` / `ValueListenable` 渲染角标，与 `currentIndex` 解耦
- **React Native**　独立 `badgeCount` prop 渲染角标，切 Tab 不改计数
- **SwiftUI**　独立 `.overlay(alignment: .topTrailing)` 渲染角标视图

- **01 极简深色五等分导航**：
  > 移动端底部导航采用深黑悬浮圆角胶囊（预留底部安全区），5 个入口等宽、图标与文字上下排列；选中态纯白高亮、未选中低饱和灰，关键入口右上角放紧凑红色数字角标；图标和文字共用选中态，数字角标状态独立管理，切页不丢失计数。

### 02 悬浮胶囊 + 中央主操作（`Floating Capsule + Center Modal CTA`）

**适用**　社交发帖、记账、打卡、速记等存在单一高频创建动作的产品

浅色悬浮胶囊 5 槽位，中间放大高对比圆形 `+` 主操作按钮；点击 `+` 向上平滑展开半透明毛玻璃操作面板（模糊 `26px`），提交后收起并同步回显页面；导航栏与弹层分层管理。

- `centerModalBlur`　背景模糊 `26px`（中端移动机可按 `popup-motion-system` 降级至 `12px–18px`）　中央 `+` 展开半透明毛玻璃操作面板，保留底层页面空间上下文

**02 中央 `+` 毛玻璃弹层**
- **CSS / Mobile Web**　独立更高 `z-index` 弹层 + `backdrop-filter: blur(26px)`，提交回写页面列表状态
- **微信小程序**　`cover-view` 或自定义浮层（`z-index` 高于底栏）+ `backdrop-filter`
- **Flutter**　`Stack` 分层或 `showModalBottomSheet` 叠加 `BackdropFilter(sigmaX/Y: 18–26)`
- **React Native**　独立 `Modal` / 悬浮层 + `BlurView`（`expo-blur`），不改变当前 Tab 路由
- **SwiftUI**　`.sheet` 或同级 `ZStack` 浮层配 `.ultraThinMaterial`

- **02 悬浮胶囊 + 中央主操作弹层**：
  > 浅色悬浮圆角胶囊底栏分 5 个槽位，中间突出放大高对比圆形加号按钮；点击加号在底栏上方平滑展开半透明毛玻璃操作面板（背景模糊约 `26px`），提交输入后弹层收起且页面内容同步回显；导航栏与弹层分层管理，开关弹层不改变当前页签选中态。

### 03 分组式双胶囊（`Split-Group Floating TabBar`）

**适用**　健身/饮食追踪、工具+社区混合型 App（清晰隔离核心功能与个人/消息入口）

打破 5 等分，把深色半透明底栏拆成**左右两个独立胶囊（中间留白）**：左侧放 3 个核心业务入口，右侧放通知图标 + 圆形头像；**物理分开布局，但共用同一选中状态**（点头像亮白色外环）。

- `avatarFocusRing`　`2px` 纯白外环（选中时点亮，切回左侧入口时熄灭）　分组式底栏里头像入口的清晰选中态反馈

**03 左右分组共享选中态**
- **CSS / Mobile Web**　外层 `display: flex; gap: 12px` 放两个胶囊，共享同一 `activeKey`；头像选中加 `outline: 2px solid #fff`
- **微信小程序**　两个并排 `view` 胶囊共用同一 `activeKey`，头像选中切 `ring-active` class
- **Flutter**　`Row` 放两个独立 `DecoratedBox` 胶囊共享 `activeIndex`；头像选中加 `Border.all(color: Colors.white, width: 2)`
- **React Native**　两个并排 `View` 胶囊共用同一状态；头像选中加 `borderWidth: 2, borderColor: '#fff'`
- **SwiftUI**　`HStack(spacing: 12)` 放两胶囊共享 `@State var activeTab`；头像加 `.overlay(Circle().stroke(.white, lineWidth: 2))`

- **03 分组式双胶囊导航**：
  > 将深色半透明悬浮底栏拆成左右两个独立胶囊（中间留白）：左侧放 3 个核心业务入口（图标+文字），右侧放通知图标与圆形头像；两个区域虽物理分开布局，但全局共用唯一选中态——点左侧更新常规高亮，点右侧头像显示 `2px` 白色外环并自动取消左侧选中。

### 04 极简顶部滑动指示线（`Minimal Top-Line Indicator TabBar`）

**适用**　地图出行、效率工具、阅读与数据分析等追求轻盈留白的浅色 App

浅色圆角胶囊 5 等分，去掉厚重选中背景色块，仅在底栏顶部用一根极简细线标识当前页签；图标和文字固定原位，切换时细线以 **`320ms`** 缓动同步滑移。

- `topLineDuration`　`320ms` 缓动滑移（图标与文字原位锁死不跳动）　极简顶部滑动指示线与页面切换严格同步，轻盈克制

**04 顶部 `320ms` 滑动细线**
- **CSS / Mobile Web**　绝对定位顶边细线 `transform: translateX(calc(index * 100%)); transition: 320ms cubic-bezier(...)`
- **微信小程序**　根据 `selected * 20%` 更新指示线 `transform: translateX(...)`（`320ms`）
- **Flutter**　`AnimatedAlign` / `AnimatedPositioned(duration: 320ms)` 驱动顶部细线，文字图标原位不动
- **React Native**　Reanimated `withTiming(index * slotWidth, { duration: 320 })` 驱动顶部细线
- **SwiftUI**　`.matchedGeometryEffect(id: "topLine", in: ns)` 配 `.animation(.easeInOut(duration: 0.32))`

- **04 极简顶部滑动指示线导航**：
  > 浅色悬浮圆角胶囊 5 等分，图标与文字固定原位不动，取消厚重选中底块，仅在底栏顶部用一根极简细线标识当前页签；点击其他入口时细线以 `320ms` 缓动平滑移动，与页面切换保持同步。

### 05 半透明展开式工具托盘（`Glass Pill + Expandable Tool Tray`）

**适用**　AI 工具、创作类 App、二级功能较多但希望底栏极简的深色/氛围系产品

深色半透明毛玻璃材质 + 细微边缘高光（适配氛围背景）；底栏只保留 4 个最高频纯图标入口，其余低频项（设置/历史/收藏）收进最右「**六点菜单**」；点开平滑展开工具托盘、选完自动收起，**展开态与导航选中态分开管理**。

- `toolTrayTransition`　位移 + 透明度缓动展开（选中二级功能后自动收起）　六点折叠工具托盘的轻量进出过渡，不抢占路由状态

**05 六点工具托盘解耦**
- **CSS / Mobile Web**　独立 `trayOpen` 布尔态，在底栏上方 `opacity + translateY` 过渡展开，点击菜单项自动 `setTrayOpen(false)`
- **微信小程序**　独立 `trayOpen` data 字段控制上方工具卡片显隐与过渡，不修改 `selected`
- **Flutter**　独立 `bool _trayOpen` 控制 `AnimatedSlide` + `AnimatedOpacity` 托盘，选中后置 `false`
- **React Native**　独立 `trayOpen` 状态驱动上方悬浮面板位移与透明度，选中回调自动关闭
- **SwiftUI**　独立 `@State var isTrayOpen = false` 控制上方托盘 `.transition(.move(edge: .bottom).combined(with: .opacity))`

- **05 半透明展开式工具托盘导航**：
  > 深色半透明毛玻璃悬浮底栏配细微边缘高光，左侧放 4 个高共识常用纯图标入口，最右侧放六点菜单按钮；点击六点按钮在底栏上方以位移+透明度缓动平滑展开隐藏工具列表，选择功能后自动收起；菜单展开态与导航当前路由选中态严格分开管理。

## 协同与边界

- **与 [popup-motion-system.md](popup-motion-system.md) 协同**：中央 `+` 按钮触发的毛玻璃面板或标志性转场可复用弹窗动效体系（含 `settleDelay` 与中端机模糊降级）；**高频普通 Tab 切换必须保持瞬切或 `320ms` 轻滑细线，严禁给每次切 Tab 加全屏圆形扩散拖慢效率**。
- **与 [kinetic-controls-interactions.md](kinetic-controls-interactions.md) 协同**：若底栏希望用「实体底块滑动」而非「顶部细线」，可直接复用 `02 弹性拉伸标签` 的 `Spring 280/26` + 距离耦合拉伸参数。
- **与 `admin-design-playbook/references/sidebar-menu-patterns.md` 分工**：管理后台（桌面/宽屏）用 `sidebar-menu-patterns.md`；移动端 App 与小程序底部导航统一以本规范为准。

## 6. 克制原则与反例（什么时候不要用）

- **避免纯图标底栏塞进含义模糊的生僻入口**：
  - **反例**：类似第 5 种无文字纯图标底栏，放 4 个抽象几何图标让新用户根本猜不出点进去是什么。
  - **替代**：纯图标底栏仅限「首页、发现/面板、数据/趋势、收藏/背包」等高共识通用符号；业务专有概念优先保留图标+短文字（1–4 字）。
- **避免把超过 5 个平级入口硬塞进同一条胶囊**：
  - **反例**：底栏硬放 6–7 个等分 Tab，文字折行挤压、拇指极易误触。
  - **替代**：超出 4–5 个入口时，改用 **05 四入口 + 六点展开托盘** 或 **03 左右分组胶囊**。
- **避免底部悬浮胶囊直接贴死屏幕底边或挡住列表底部按钮**：
  - **反例**：未适配 `safe-area-inset-bottom` 导致在全面屏手机上和系统上滑条打架，或列表最后一条数据永远被胶囊盖住点不到。
  - **替代**：底栏叠加安全区外边距，所有主页面滚动容器底部同步留出 `底栏总高 + 安全区 + 16px` 净空。
- **避免点开中央 `+` 或六点菜单时把当前 Tab 选中态清空或错位**：
  - **反例**：原本在「消息」页，点一下六点菜单再关掉，底栏高亮跳回了「首页」。
  - **替代**：严格分离 `activeTab` 与 `overlayState`（弹层/托盘开关）。

## 无障碍与回归

- **触控与无障碍**：每个底栏槽位最小点击热区 `≥ 44 × 44pt`（Android `≥ 48 × 48dp`）；纯图标入口（如第 5 种与右侧头像/通知）必须补全语义标签（`aria-label` / `Semantics`）；开启减少动效时，`320ms` 指示线与工具托盘改为柔和淡切。
- **回归检查项**：
  1. 是否预留了底部安全区且页面底部内容未被悬浮底栏遮挡？
  2. 切换页面时角标计数是否保持独立不被重置？
  3. 点击中央 `+` 弹层或六点工具托盘再关闭后，当前页面路由选中态是否完好不变？
  4. 分组胶囊点击右侧头像时，左侧常规 Tab 选中态是否自动互斥取消？
