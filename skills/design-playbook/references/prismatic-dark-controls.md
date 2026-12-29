# 暗黑微光基础控件与单时间源计时器规范（Prismatic Dark Controls）

- **来源 / 灵感**：《提升 AI 设计灵感：9 种创意审美控件交互》（西瓜同学暗黑微光控件体系去重精炼版）
- **适用端**：跨端通用（App / 小程序 / Web / Flutter / React Native / SwiftUI）
- **核心一句话**：暗黑界面的高级感不靠大面积刺眼霓虹，而靠**深色哑光表面 + `1.5px` 细渐变微光描边 + 亮度差表状态**，再配以**单数据源同步（如毫秒级计时器驱动向上取整秒数与精确圆弧）和清晰的操作边界反馈**。

---

## 1. 暗黑微光视觉基线与去重说明

### 视觉基线（`Prismatic Micro-Glow`）
- **克制发光纪律**：主表面保持低饱和深色哑光底，多色渐变只收束在 **`1.5px` 细描边**、进度轨道或倒计时圆弧上，外溢光晕柔和低透明，绝不整块填充刺眼高饱和色。
- **亮度即状态（Luminance as State）**：用边缘与图标亮度差直接传达状态（例如开关关态边缘亮度 `42%` ↔ 开态 `100%`；步进器触达上下限时按钮自动降亮并禁用），减少多余文字提示。

### 跨文档去重索引（避免重复造轮子）
本系列中其余 3 类控件已由同仓库更高阶规范覆盖，需使用时直接复用并套用上方 `1.5px` 暗黑微光皮肤即可：
- **共享背景选择器** → 复用 [kinetic-controls-interactions.md](kinetic-controls-interactions.md) `02 弹性拉伸标签`（补齐 `Spring 280/26` 与距离拉伸）；
- **动态渐变滑杆** → 复用 [web-interactions.md](web-interactions.md) `07 分档拖动条` + 单份数值同时驱动轨道填充长度、滑块位置与等宽读数；
- **动态光影卡片** → 复用 [kinetic-controls-interactions.md](kinetic-controls-interactions.md) `06 3D 悬停高光翻卡` 的轻量 2D 变体（去除 3D 翻面，仅保留指针反射高光 + 点击原地切换收藏徽章）。

## 控件与状态机

### 01 亮度联动渐变开关（`Luminance Glow Switch`）

**适用**　暗黑模式设置项、硬件开关、AI 功能开关

`1.5px` 渐变描边；关闭时边缘亮度 **`42%`**、开启提至 **`100%`**；滑块位移、边缘亮度与状态文案（`OFF / ON`）同步过渡。

**01 亮度联动开关**
- **CSS / Web (React)**　伪元素 `1.5px` 渐变描边 + `opacity: 0.42 → 1` 同步 `translateX` 与文案切换
- **Flutter**　`AnimatedContainer` 同步驱动 `ShaderMask` 渐变边透明度（`0.42 ↔ 1.0`）与 `AnimatedAlign` 滑钮
- **React Native**　Reanimated `withTiming` 同步更新渐变边框 `opacity`（`0.42→1`）与滑块 `translateX`
- **SwiftUI**　`.overlay(Capsule().strokeBorder(gradient, lineWidth: 1.5).opacity(on ? 1 : 0.42))` + 滑钮动画

### 02 逐字收敛搜索框（`Live-Count Glow Search`）

**适用**　本地素材检索、颜色/标签/文档快速过滤

`1.5px` 渐变边缘极简搜索框；每键入一个字符就实时更新下方结果计数徽章（如 `128 → 16`），无需回车即可感知筛选范围收窄。

**02 逐字收敛搜索**
- **CSS / Web (React)**　受控输入 `onChange` 实时过滤数组并驱动下方结果计数胶囊（配 `tabular-nums`）
- **Flutter**　`TextField(onChanged)` 实时计算匹配数并驱动下方 `AnimatedSwitcher` 计数胶囊
- **React Native**　`TextInput(onChangeText)` 实时更新筛选结果数并渲染紧凑计数徽章
- **SwiftUI**　`TextField` 绑定查询词，计算属性驱动下方 `.contentTransition(.numericText())` 计数徽章

### 03 真实分块进度闭环（`Chunked Progress-to-Done`）

**适用**　文件上传/读取、模型下载、批量导入任务

按真实已读字节/分块（如 `17/24 → 24/24`）驱动多色渐变进度条与百分比；达 `100%` 时左侧图标无缝切**对勾**、右侧百分比切 **`Done`**。

**03 分块进度闭环**
- **CSS / Web (React)**　真实流/分块回调更新 `loaded / total` 驱动渐变条宽；`progress === 1` 切换对勾图标与 `Done`
- **Flutter**　`Stream` / 分块进度驱动 `LinearGradient` 宽度；`1.0` 时 `AnimatedSwitcher` 切对勾与 `Done`
- **React Native**　上传/读取回调更新 `Reanimated` 进度条宽；完成态切图标与文案
- **SwiftUI**　实测进度绑定渐变胶囊宽；完成时 `.transition(.scale.combined(with: .opacity))` 切对勾

### 04 单时间源环形计时器 ⭐（`Single-Clock Focus Timer`）

**适用**　专注番茄钟、倒计时器、训练/冥想计时、验证码/任务读秒

**同一份毫秒级 `remainingMs` 同时驱动两处**：中心数字**向上取整**（`Math.ceil(remainingMs / 1000)`，防剩 `0.8s` 提前显 `0`），外圈渐变弧长按**精确百分比**连续收缩；四态闭环：**运行 → 暂停同时冻结 → 继续原位续跑（绝不重头） → 归零补全 `100%` 圆环切对勾，点击完成态可一键重启**。

**04 单时间源环形计时器**
- **CSS / Web (React)**　单一 `remainingMs` + `requestAnimationFrame`（记录 `endAt` 防漂移）；`Math.ceil(ms/1000)` 显秒、SVG `stroke-dashoffset` 显精确弧长；暂停存 `remainingMs`，归零补满环切 `Done`
- **Flutter**　`Ticker` / `AnimationController` 维护单一 `remainingMs`；`CustomPaint` 绘 `remainingMs / totalMs` 渐变圆弧，中心 `Text` 显示 `(remainingMs / 1000).ceil()`；暂停 `stop()`、继续 `forward()`
- **React Native**　单一 `remainingMs` + `requestAnimationFrame` 驱动 `react-native-svg` 圆弧 `strokeDashoffset` 与 `Math.ceil` 秒数；暂停冻结，归零满环切对勾
- **SwiftUI**　`TimelineView(.animation)` 基于单一起止时间戳算 `remainingMs`；`Circle().trim(from: 0, to: ratio)` 同步 `ceil(remainingMs / 1000)`

- **避免倒计时用两套独立计时器驱动数字与圆弧**：
  - **反例**：用 `setInterval(1000)` 改数字、用 CSS `transition: 4s linear` 缩圆弧，一旦暂停或切后台回来，数字和圆弧彻底错位；或直接 `Math.floor` 导致还剩 `0.9s` 就显示 `0:00`。
  - **替代**：强制**单一毫秒数据源 `remainingMs`**，`Math.ceil` 出秒数、精确比例出弧长；暂停冻结同一读数，继续从该毫秒无缝续跑。

- **单时间源环形动态计时器（核心推荐）**：
  > 设计深色表盘环形倒计时器，渐变圆弧外圈 + 居中大号等宽数字。必须由**同一份毫秒级 `remainingMs`** 同时驱动两处变化：中心数字对剩余秒数**向上取整**（`Math.ceil`），渐变圆弧长度按 `remainingMs / totalMs` 精确比例连续收缩。点击暂停时数字与圆弧同时冻结在当前读数；再次点击从暂停位置继续而不是重新开始；归零到 `0ms` 时外圈补全 `100%` 圆环、中心切换为对勾与 `DONE`，点击完成态可重新开始计时。

### 05 边界自表达步进器（`Boundary-Aware Stepper`）

**适用**　温控调节、字号/倍率步进、人数/数量选择器

按固定步长（如 `±1.5`）加减数值；达到上限或下限时，对应 `+` / `-` 按钮**自动降低亮度并停止响应（Disabled）**，不弹报错 Toast，控件自身传达极值边界。

**05 边界自表达步进器**
- **CSS / Web (React)**　`atMin = value <= min` / `atMax = value >= max` 直接绑定按钮 `disabled` + 低亮度（如 `opacity: 0.35`）与 `cursor: not-allowed`
- **Flutter**　`onPressed: atMax ? null : increment`，禁用态自动降暗透明度并阻断点击与触觉
- **React Native**　`disabled={atMax}` 同步降透明度至 `0.35` 并阻断 `onPress`
- **SwiftUI**　`.disabled(value >= max)` + `.opacity(value >= max ? 0.35 : 1)`

- **避免步进器触达上下限还允许点击并弹报错 Toast**：
  - **反例**：已经到最高值 `26.0°C`，`+` 按钮依然高亮可点，点一下弹个「不能再高了」提示。
  - **替代**：到达边界即刻降亮禁用对应按钮，用视觉与触控状态自身说明边界。

### 06 预览与提交分离评分（`Preview-Then-Commit Rating`）

**适用**　评价打分、满意度收集、内容质量标注

维护 **`previewRating`（悬停预览）** 与 **`committedRating`（已选确认）** 两个独立状态：悬停仅预览星级高亮，移开立即恢复原评分；只有真正点击才更新已选星数，并展示 **`1.7s`** 短暂感谢反馈后自动收起。

**06 预览/提交分离评分**
- **CSS / Web (React)**　独立 `hoverVal` 与 `rating`：`display = hoverVal ?? rating`；`onMouseLeave` 清空 `hoverVal`；`onClick` 写 `rating` 并显示 `1.7s` 反馈条
- **Flutter**　桌面/Web 用 `MouseRegion` 写 `hoverVal`，移动端支持横向滑扫预览、松手提交；`Future` / 单控制器展示 `1.7s` 轻提示
- **React Native**　移动端手势滑扫更新 `preview`，松手写入 `committed` 并触发 `1.7s` 轻反馈
- **SwiftUI**　独立 `@State var preview: Int?` 与 `committed: Int`；提交后 `Task.sleep(for: .seconds(1.7))` 收起反馈

- **避免星级评分悬停直接修改真实评分或无确认反馈**：
  - **反例**：鼠标扫过星星就把已提交评分改掉了，或者点击后毫无回应让用户反复狂点。
  - **替代**：严格分离 `preview` 与 `committed`，点击后给出约 `1.7s` 克制感谢提示自动收起。

## 工程、反例与组合提示词

- **避免暗黑微光界面遍地彩虹描边**：
  - **反例**：列表里 20 个按钮、卡片、输入框全都开启高亮多色渐变外发光，视觉迅速廉价且刺眼。
  - **替代**：仅在焦点控件、激活态或主操作容器启用 `100%` 微光描边，其余静止/关闭态压暗至 `≤ 42%` 或纯低对比灰边。

- **等宽数字与防抖动**：滑杆读数、搜索结果计数、上传百分比、环形倒计时、步进器数值全部强制开启等宽数字（`tabular-nums` / `FontFeature.tabularFigures()`）。
- **计时器防后台漂移**：环形计时器不可依赖累加固定 `16ms` 步长，必须按 `endTimestamp - Date.now()` 计算真实 `remainingMs`，暂停时锁定剩余毫秒，恢复时重算 `endTimestamp = Date.now() + remainingMs`。
- **无障碍兜底**：
  - 开关需带 `role="switch"` + `aria-checked`，不能仅靠边缘亮度 `42% / 100%` 区分状态；
  - 步进器需带 `aria-disabled` 与 `aria-valuemin / max / now`；
  - 评分控件在触屏端（无 hover）降级为点击或水平滑动预览松手提交，键盘支持左右方向键选星。

- **亮度联动开关 + 边界自表达步进器**：
  > 控件采用深色哑光底 + `1.5px` 细渐变描边。开关切换时同步联动滑块位移、状态文案与边缘亮度（关态 `42%`、开态 `100%`）；数值步进器按固定步长增减，达到上限或下限时对应 `+`/`-` 按钮自动降亮并禁用，不弹报错提示。
- **预览/提交分离评分 + 真实分块进度**：
  > 星级评分严格拆成 `preview`（悬停预览）与 `committed`（已选确认）两态：悬停仅预览高亮，移开恢复原评分，只有真正点击才提交并显示 `1.7s` 短暂感谢反馈。文件进度控件按真实已读字节/分块驱动渐变进度条，达到 `100%` 时同步切换为对勾图标与 `Done` 状态。
