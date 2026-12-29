# 动态图标交互与克制规范（Morphicons & Lordicon 选型体系）

- **来源 / 灵感**：《2 个图标库让 AI 拥有更高级的交互审美》（动态图标状态切换 + 操作反馈 + 三条图标规则）
- **适用端**：全端通用（Web / React / Vue / Flutter / 移动端 / 管理后台 Dashboard）
- **核心一句话**：点击图标不做生硬硬切——**状态来回切用线条变形，一次性结果用微动画反馈，全页只给最常点的少数几个位置加动效**。

---

## 1. 三条黄金图标规则（`ICON.md` 纪律）

1. **两种状态来回切 → 用变形图标（`Morph Icon`）**：旧图标不消失换新，原有线条移动、旋转、重组自然过渡到下一状态。
2. **一次性操作反馈 / 空状态 / 加载 → 用动态反馈图标（`Motion Feedback Icon`）**：操作完成后用一小段微动画直接告知「发生了什么」，减少文字解释。
3. **克制原则（Less is More）**：**全都在动太吵**！单个核心页面只给 **3–6 个最高频点击或最需反馈的位置** 加动态图标，其余图标保持静止，反而更能突出精致感。

---

## 2. 两类动态图标选型矩阵

| 类别 | 代表库 / 风格 | 核心机制 | 典型配对 / 场景 | 适用位置 |
|---|---|---|---|---|
| **变形图标**<br>`State Morph` | `Morphicons`（或纯 SVG 变形） | 线条平移、旋转、路径重组，双向可逆，用户每次点击都能看清状态变化过程 | · `Menu ↔ Close`（汉堡菜单 ↔ 关闭）<br>· `Plus ↔ Close`（加号 ↔ 关闭/取消）<br>· `Play ↔ Pause`（播放 ↔ 暂停）<br>· `Sun ↔ Moon`（浅色 ↔ 深色主题）<br>· `Circle ↔ Tick`（空心圆 ↔ 对勾完成） | 导航栏开关、侧边栏折叠、播放控件、深浅色开关、待办勾选框、悬浮新建按钮（FAB） |
| **动态反馈图标**<br>`Action Motion` | `Lordicon`（或 Lottie / 轻动画） | 自带一段主题色可定制的微动画，触发后播放一次（或加载期间循环） | · `Send → Sent`（纸飞机飞出 → 对勾）<br>· `Loading`（轻量循环加载环）<br>· `Empty State`（列表清空后空盒图标轻晃）<br>· `Done Toast`（完成提示徽标微动） | 表单/消息发送、导出/同步状态、空列表/空结果页、Toast 完成提示、官网特性卖点图标 |

---

## 3. 工程实现策略（轻量优先，避免依赖膨胀）

1. **双向变形（`Morph Icon`）— 优先零依赖纯代码实现**：
   - **Web（React / Vue / CSS）**：用单组内联 `<svg>`（2–3 条 `<line>` / `<path>`）配合 CSS `transform`（`rotate` / `translate`）或 `stroke-dashoffset` + `cubic-bezier(0.34, 1.56, 0.64, 1)` 实现双向平滑变形；零外部包体积，天然继承 `currentColor` 主题色。
   - **Flutter**：优先用内置 `AnimatedIcon`（如 `menu_close`、`play_pause`）或轻量 `CustomPainter` + 单一 `AnimationController` 做线条插值。
   - 仅在需要快速原型或海量现成变形对时，再引入 `Morphicons` 类库。
2. **一次性反馈（`Motion Feedback Icon`）— 简单手写，复杂按需引入**：
   - 简单对勾描边、轻晃（shake/wiggle）、循环加载环优先用轻量 CSS Keyframes / SVG 路径动画实现；
   - 复杂多元素叙事反馈（如纸飞机起飞轨迹、精致空状态插画微动）再按需引入 **Lordicon**（Web）或 **Lottie**（Web / Flutter），且必须将线条/填充色绑定到当前页面主题主色（如 `primary` / `accent`）。

---

## 4. 克制与无障碍护栏

- **管理后台特别约束**：后台页面高密度展示数据时，动态图标仅限用于「侧栏折叠、主题切换、发送/导出反馈、列表空状态」，**严禁给表格每一行操作图标或左侧导航全部图标加常驻循环动画**。
- **减少动效兜底**：监听 `prefers-reduced-motion: reduce`（Web）或 `MediaQuery.maybeDisableAnimationsOf(context)`（Flutter），系统关闭动效时直接切换至目标静态图标。
- **线条统一**：页面内所有动态图标与静态图标保持一致的描边粗细（如 `1.75px–2px`）和端点圆角（`stroke-linecap: round`），防止动静图标混用时出现割裂感。
