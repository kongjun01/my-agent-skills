---
name: design-playbook
description: Personal cross-project UI/UX, motion, and interaction design playbook distilled from curated design videos and teardowns. Use when designing or polishing popups, sheets, micro-interactions, motion curves, transitions, data typography, or visual hierarchy in any Web, Flutter, React, or mobile project — OR when the user asks to save/archive a newly analyzed video design guide into their personal design playbook.
---

# Design Playbook（个人跨项目设计思路库）

本 Skill 收录从优质设计分享视频与交互拆解中提炼出的**跨项目、跨技术栈通用设计思路**。所有条目均已去除具体业务色值与项目文件路径，专注于可复用的设计原则、参数基线、反例与克制原则。

## 一、执行工作流（先定义 → 确认方向 → 四步落地）

新建完整页面或做大幅视觉改版时，**不要一上来直接拼模板代码**，按以下节奏推进：
1. **先明确页面定义（Brief）**：快速确认 4 件事——目标用户是谁、首屏要传达什么、需要哪些内容区块、每个区块解决什么问题（复杂页面可先落一份 `spec.md`）。
2. **先做设计判断并确认**：基于页面目标，结合下方索引读取 1–2 篇最相关的 `references/*.md`，先向用户说明「视觉方向 + 首屏布局原则 + 用色纪律 + 核心交互」，确认后再开写；若用户描述较口语化，可先配合 **`ui-term`** Skill 翻译成标准术语。
3. **四步落地**：按 `01 骨架结构 → 02 视觉/素材位 → 03 排版与数据层级 → 04 样式与动效交互` 完整实现。
4. **守住边界**：项目自身的品牌色、主题 Token 与文件路径以当前项目的 `DESIGN.md` 或主题文件为准；严守每篇文档里的「克制原则」与无障碍兜底。

## 二、设计思路索引表

| 主题文件 | 核心内容 | 适用场景 | 关键词 |
|---|---|---|---|
| [references/popup-motion-system.md](references/popup-motion-system.md) | 生产级动效参数体系（`PopupMotion`）、六种高级弹窗（毛玻璃、圆环计数、刻度尺原地展开、照片抽屉、原地 3D 翻面、下拉撕口展开）、六种微交互（完成迸发、联动滚翻、叠卡扇开、圆形扩散、吸附画线、惯性滚轮）与克制/合规护栏 | 弹窗重构、弹窗质感升级、按钮完成反馈、主题/入口转场、会员卡/签到/活动弹窗、Flutter/React/移动端交互抛光 | `popup`, `modal`, `sheet`, `motion`, `animation`, `micro-interaction`, `haptics`, `glassmorphism`, `3d-flip`, `circle-reveal`, `弹窗`, `动效`, `微交互` |
| [references/web-interactions.md](references/web-interactions.md) | 10 个 Web 高级交互（含统一弹性缓动 `cubic-bezier(0.34,1.56,0.64,1)` 与全页单高亮色纪律）：滚动钉住叙事、情境光标、磁吸按钮、图标展开标签、导航悬停指示块、角落扩散悬停、分档拖动条、跟手读数柱状图、悬停跟随预览图、圆形扩散换肤（`View Transitions`），并明确标注 C 端官网与管理后台的适用/禁用边界 | Web 官网/产品展示页交互升级、管理后台悬停/导航/分档滑块/柱状图扫读/换肤抛光 | `web`, `hover`, `scroll`, `sticky`, `cursor`, `magnetic`, `sliding-nav`, `clip-path`, `slider`, `scrubbing-chart`, `view-transitions`, `Web交互`, `悬停`, `滚动叙事`, `跟手读数` |
| [references/editorial-landing-patterns.md](references/editorial-landing-patterns.md) | 3 套成体系的 C 端网页美学流派（窄体海报风、素白画廊风、纸感衬线风）+ 9 种高阶滚动/切换/展厅展示交互（弧线入场、绘线刻度、形态重组、前翻换字、FLIP 筛选、两级反馈空间叠卡 `6px/600ms`、资料库三段时序联动 `200ms/300ms/1.5s`、圆弧卡带 + `280ms/420ms` 90° 侧面换图、五切片悬停回正 + `45ms` 紧凑遮罩揭开与预加载） | 活动落地页、品牌官网首页、个人主页/作品集、品牌资料库、产品定制工坊、艺术展厅页 | `landing`, `editorial`, `poster`, `gallery`, `serif`, `pinned-section`, `card-flip`, `scroll-morph`, `filter-grid`, `arc-deck`, `edge-swap`, `sliced-gallery`, `inspector-sync`, `落地页`, `官网`, `个人主页`, `资料库`, `侧面换图`, `切片展厅` |
| [references/animated-icons.md](references/animated-icons.md) | 动态图标选型与三条黄金克制规则：双向状态切换用变形图标（`Morphicons` / 零依赖 SVG 线条重组），一次性操作反馈与空状态用动态反馈图标（`Lordicon` / Lottie），全页只给 3–6 个最高频点加动效，含 Web/Flutter 轻量优先实现策略 | Web/App/管理后台按钮状态切换、主题开关、播放/勾选、发送反馈、空状态页图标抛光 | `icon`, `morph-icon`, `morphicons`, `lordicon`, `lottie`, `svg-morph`, `empty-state`, `micro-interaction`, `动态图标`, `变形图标`, `图标动效`, `空状态` |
| [references/mobile-app-layout-patterns.md](references/mobile-app-layout-patterns.md) | 移动端 App 六大核心排版、卡片手势与页面接力规范（`01 GRID` 中轴对齐与按钮降权、`02 STACK` 扇形层叠 + 外置固定控件 + 首页层叠/平铺对比、`03 REVEAL` 2.x/1.x 局部露出、`04 SNAP` 对齐标题左沿温和吸附、`05 SWIPE DECK` 阈值滑卡回弹/后卡递补与计数同步、`06 HERO DETAIL` 列表小图↔详情大图双向接力展开收回 + 空状态直达闭环），含跨端原语与 AI 提示词 | 移动端 App 与小程序首页/列表/详情流、多封面轮播、探索滑卡堆、横向模板列表与列表进详情转场抛光 | `mobile`, `app`, `mini-program`, `grid-alignment`, `fanned-card-stack`, `partial-card-reveal`, `scroll-snap`, `swipe-deck`, `hero-transition`, `container-transform`, `empty-state`, `App设计`, `移动端排版`, `扇形层叠`, `局部露出`, `滚动吸附`, `滑卡回弹`, `图片展开` |
| [references/mobile-onboarding-aesthetics.md](references/mobile-onboarding-aesthetics.md) | 移动端 App 引导页五大美学与转场系统（`01 焦点` 1.7× 主体越界压字、`02 配色` 低明度光晕 + 单强调色专供斜体词与滑块、`03 排版` 纸感杂志非对称构图与冻结版心复用、`04 转场` 520ms 共享元素形态变形 + 90ms 错峰文案、`05 规范` 多屏数值化锁死底栏与动静分离），含跨端原语与五套 AI 提示词模板 | 移动端 App 引导页（Onboarding）设计、首屏视觉张力升级、氛围型暗色页、杂志/美学类启动页、多屏连续转场与设计规范搭建 | `onboarding`, `focal-point`, `edge-bleed`, `atmosphere`, `spotlight`, `editorial-mobile`, `shared-element`, `hero-transition`, `persistent-chrome`, `引导页`, `首屏焦点`, `光晕层次`, `杂志排版`, `共享元素转场`, `多屏规范` |
| [references/mobile-bottom-nav-patterns.md](references/mobile-bottom-nav-patterns.md) | 移动端 App 与小程序五大悬浮底部导航规范（极简深色五等分 + 独立角标、悬浮胶囊 + 中央 `+` 毛玻璃 `26px` 弹层、左右分组双胶囊共享选中态 + 头像白环、浅色顶部 `320ms` 滑动细线、半透明 4 图标 + 六点展开工具托盘），含路由/弹层/角标三态解耦、底部安全区与 Web/小程序/Flutter/RN/SwiftUI 跨端原语 | App 与微信小程序底部 TabBar 设计、悬浮胶囊导航重构、中央发布入口、多入口折叠托盘、分组底栏 | `tabbar`, `bottom-nav`, `floating-nav`, `mini-program`, `safe-area`, `split-tabbar`, `tool-tray`, `top-indicator`, `底部导航`, `悬浮底栏`, `小程序底栏`, `胶囊导航`, `工具托盘` |
| [references/kinetic-controls-interactions.md](references/kinetic-controls-interactions.md) | 10 个苹果式精密与硬件拟物控件交互规范：拟物旋钮垂直手势映射 + `±2.2` 滞回吸附（中心数字恒 `0°` 水平）、距离耦合弹性拉伸标签（`Spring 280/26`, `1.22×/1.42×`）、四态长按确认（`95%` / `1.15s`）、双向滚动点赞计数、逐位 Diff 翻页计数（`340ms`）、3D 悬停高光与点击翻卡解耦（`620ms`）、原地锚定命令栏、单数据源 EQ 跨控件联动、机械键帽下沉+收窄阴影+LED 锁定、填充与描边双独立状态正交矩阵 | App/Web 精密与拟物交互控件抛光、旋钮/硬件按键/音序器/日历矩阵、分段开关、高危长按防误触、点赞计数、KPI 翻牌数字、命令面板与多控件联动 | `kinetic`, `skeuomorphic`, `tactile`, `apple-like`, `knob`, `detent`, `keycap`, `led-latching`, `dual-state-matrix`, `elastic-tabs`, `hold-to-confirm`, `split-flap`, `tilt-card`, `command-palette`, `eq-sync`, `苹果式交互`, `拟物设计`, `旋钮吸附`, `机械按键`, `状态区分`, `弹性标签`, `长按确认`, `翻页计数` |
| [references/prismatic-dark-controls.md](references/prismatic-dark-controls.md) | 暗黑微光描边视觉基线（深色哑光面 + `1.5px` 细渐变边 + 亮度差表状态）与 6 个净新增基础控件状态机：亮度联动开关（`42%↔100%`）、逐字收敛计数搜索框、真实分块进度→对勾 `Done` 闭环、单时间源环形计时器（`Math.ceil` 秒数 + 精确弧长 + 暂停原位续跑 + 归零补圆重启）、边界自表达步进器、预览/提交分离星级评分（`1.7s` 轻反馈） | 暗黑模式 App/Web/小程序基础控件升级、专注倒计时/番茄钟、温控/数量步进器、上传读取进度条、星级评分与实时筛选搜索框 | `dark-mode`, `prismatic`, `glow-border`, `focus-timer`, `countdown`, `single-clock`, `stepper`, `rating`, `upload-progress`, `glow-switch`, `暗黑微光`, `渐变描边`, `环形计时器`, `步进器`, `星级评分`, `进度闭环` |

---

## 三、新视频设计思路一键入库 SOP

> 仅在用户明确要求「保存/沉淀新设计思路」时执行；平时写 UI/做设计只需要按上方索引直接读取同目录下的 `references/*.md` 即可。

当用户说「把这套设计思路保存到 `design-playbook`」「沉淀这个视频的设计思路」或发来本地视频/分析文档要求拆解入库时，按以下 4 步执行：

1. **动态定位 Git 仓库（不写死本机路径）**：
   - 先解析当前 `SKILL.md` 的真实路径（`realpath`）并向上检测是否在 Git 仓库内（`git rev-parse --show-toplevel`）；
   - 如果当前是 `npx skills` 安装的只读副本（不在 Git 仓库内），则先向用户确认本地是否已有 `my-agent-skills` 克隆目录，或直接临时 `git clone -b master git@github.com:kongjun01/my-agent-skills.git`（若本机配置了独立 SSH Host 别名如 `github-kongjun01` 则优先使用）后在克隆目录中修改。
2. **脱敏提炼**：
   - 剥离具体项目的品牌名、专属品牌 Hex 色值（改为语义色如「品牌主色」「强调色」「表面色」）、业务专有名词和具体代码文件路径；
   - 保留真正可跨项目复用的：**核心理念、具体数值/曲线/比例参数、交互节奏拆解、适用与禁用场景（克制原则）、工程与无障碍护栏**；
   - 参考同目录下的 [references/_template.md](references/_template.md) 写入 `skills/design-playbook/references/<topic-slug>.md`（英文短横线命名，如 `editorial-grid-rhythm.md`）。
3. **更新索引**：在上方「二、设计思路索引表」追加一行，填好文件名、核心内容、适用场景与中英文关键词。
4. **提交并同步**：
   - 在 Git 仓库根目录执行：
     ```bash
     git add skills/design-playbook/ && git commit -m "feat(design-playbook): add <topic-slug>" && git push
     ```
   - 提醒用户：在其他电脑（或当前通过 `npx skills` 安装的电脑）运行 `npx skills update -g` 即可同步到全部 Agent。
