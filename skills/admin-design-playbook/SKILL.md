---
name: admin-design-playbook
description: Personal cross-project Admin Dashboard & SaaS console UI/UX design playbook (navigation menus, layouts, KPI cards, tables, filters, and data visualization). Use when designing, redesigning, or polishing any admin panel, back-office console, or dashboard in Web/React/Vue/Tailwind — OR when the user asks to save/archive a new admin dashboard design idea into their admin design skill.
---

# Admin Design Playbook（管理后台样式与交互设计库）

本 Skill 专门收录**管理后台（Admin Panel / Dashboard / SaaS 控制台）**的高级样式、导航架构、信息布局、数据表格、筛选与图表设计思路。所有条目均脱敏提炼，跨项目、跨前端框架（React / Vue / Next.js / Tailwind）通用。

## 一、执行工作流（先定结构 → 选准术语 → 确认边界 → 四步落地）

新建管理后台或改版核心 Dashboard 时，**避免直接退回千篇一律的宽灰侧边栏模板**，按以下节奏推进：
1. **先明确页面定义（Brief）**：拆清 4 件事——操作角色是谁、首屏核心指标/任务是什么、有哪些功能模块与高频动作、哪些组件需要真实联动（以及哪些保持静态不造假）。
2. **先做设计判断并确认**：结合下方索引读取 1–2 篇最相关的 `references/*.md`，选定主导航骨架 + Dashboard 网格比例 + 联动状态链，向用户确认后再动手；若用户用大白话描述效果，可先配合 **`ui-term`** Skill 翻译成标准术语。
3. **四步落地**：按 `01 网格与导航骨架 → 02 数据/图表/表格占位 → 03 字体与等宽数字层级 → 04 主题色、状态与微交互` 完整实现，品牌主色与组件库以当前项目为准。

## 二、管理后台设计索引表

| 主题文件 | 核心内容 | 适用场景 | 关键词 |
|---|---|---|---|
| [references/sidebar-menu-patterns.md](references/sidebar-menu-patterns.md) | 6 种高级后台菜单模式：`Transparent Nav`（透明顶栏）、`Expanding Tab`（当前项展开文字）、`Right Rail`（右侧竖轨）、`Icon Rail + Page Title`（图标轨配大标题）、`Icon Rail + Tooltip`（图标轨加悬停提示）、`Quick Actions`（菜单旁快捷操作列），含选型速查表、AI 描述词与前端实现要点 | 新建管理后台、重构导航栏、大屏/看板去冗余侧栏、工具型后台、窄屏多入口后台、高频操作后台 | `admin`, `dashboard`, `sidebar`, `nav`, `menu`, `transparent-nav`, `expanding-tab`, `right-rail`, `icon-rail`, `tooltip`, `quick-actions`, `管理后台`, `后台菜单`, `侧边栏`, `导航` |
| [references/dashboard-layout-patterns.md](references/dashboard-layout-patterns.md) | 6 种高级 Dashboard 布局与多组件联动规范：多彩错列（`1.42fr:1fr`）、工业分区（`1.02:1:0.72` + 状态筛选/列表/右侧操作联动）、中轴观测（`292/1fr/292` + 时间轴预览）、玻璃点阵（月份带串联指标与趋势）、暖色三栏（`264/1fr/400` + 深浅分区/模式单位同步）、暗色增长（五列 KPI + `1fr/340px` + 四段错峰入场），含网格比例、圆角间距与「不造假联动」克制护栏 | Dashboard 首页设计、数据看板重构、多组件联动交互、KPI 卡片与图表排版、暗色/浅色控制台视觉升级 | `dashboard`, `layout`, `bento`, `grid`, `kpi`, `chart`, `timeline`, `glassmorphism`, `dark-mode`, `stagger`, `linked-state`, `看板`, `仪表盘`, `布局`, `图表交互`, `组件联动` |

### 跨 Skill 协同（Web 级通用微交互与动态图标）
当管理后台需要进一步打磨悬停、滑块、图表扫读、换肤或图标动效时，可直接协同调用同仓库的 **`design-playbook`** Skill：
- **Web 悬停与控件（`references/web-interactions.md`）**：
  - 后台推荐直接复用（6 个）：`04 图标展开标签`、`05 导航悬停指示块`、`06 角落扩散悬停`、`07 分档拖动条`、`08 跟手读数柱状图`、`10 圆形扩散换肤`。
  - 后台默认禁用 / 慎用（4 个）：`01 滚动钉住叙事`、`02 情境光标`（严禁在重表单/表格后台隐藏系统光标）、`03 磁吸按钮`（高频点击易误触）、`09 悬停跟随预览图`（仅媒体/素材清单页按需使用）。
- **动态图标规范（`references/animated-icons.md`）**：
  - 侧栏折叠（`Menu ↔ Close`）、深浅色开关（`Sun ↔ Moon`）、勾选框优先用零依赖线条变形；发送/导出结果与列表空状态可配轻量反馈动画，严格遵守「全页仅 3–6 个高频点动，不给表格每行加循环动画」。

---

## 三、后续管理后台设计思路一键入库 SOP

> 仅在用户明确要求「保存到管理后台设计 skill / `admin-design-playbook`」时执行；平时做后台 UI 只需直接读取同目录下的 `references/*.md`。

1. **动态定位 Git 仓库（不写死本机路径）**：
   - 先解析当前 `SKILL.md` 的真实路径（`realpath`）并向上检测是否在 Git 仓库内（`git rev-parse --show-toplevel`）；
   - 如果当前是 `npx skills` 安装的只读副本（不在 Git 仓库内），则先向用户确认本地克隆路径，或临时 `git clone -b master git@github.com:kongjun01/my-agent-skills.git`（若本机有独立 SSH Host 别名如 `github-kongjun01` 则优先使用）后再写入。
2. **脱敏提炼**：
   - 剥离具体案例的品牌名、固定业务字段与项目路径，保留**标准英文术语、适用场景、核心 AI 描述词、视觉/间距参数、前端实现要点与禁用反例**；
   - 参考同目录下的 [references/_template.md](references/_template.md) 写入 `skills/admin-design-playbook/references/<topic-slug>.md`。
3. **更新索引**：在上方「二、管理后台设计索引表」追加一行。
4. **提交并同步**：
   - 在 Git 仓库根目录执行：
     ```bash
     git add skills/admin-design-playbook/ && git commit -m "feat(admin-design-playbook): add <topic-slug>" && git push
     ```
   - 提醒用户：在其他电脑执行 `npx skills update -g`（或 `./scripts/sync.sh pull`）即可同步到全部 Agent。
