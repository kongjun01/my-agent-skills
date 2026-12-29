---
name: design-playbook
description: Personal cross-project UI/UX, motion, and interaction design playbook distilled from curated design videos and teardowns. Use when designing or polishing popups, sheets, micro-interactions, motion curves, transitions, data typography, or visual hierarchy in any Web, Flutter, React, or mobile project — OR when the user asks to save/archive a newly analyzed video design guide into their personal design playbook.
---

# Design Playbook（个人跨项目设计思路库）

本 Skill 收录从优质设计分享视频与交互拆解中提炼出的**跨项目、跨技术栈通用设计思路**。所有条目均已去除具体业务色值与项目文件路径，专注于可复用的设计原则、参数基线、反例与克制原则。

## 一、使用方式（按需读取）

1. 先浏览下方**设计思路索引表**，根据当前任务场景选择 1–2 篇最相关的 `references/*.md` 读取；不要一次性把所有参考文档全部加载进上下文。
2. 落地到具体业务项目时，**项目自身的品牌色、主题 Token 与文件路径以当前项目的 `DESIGN.md` 或主题文件为准**，本库提供交互架构、动效节奏与工程护栏。
3. 严守每篇文档里的「克制原则」与「工程护栏」（如尊重系统减少动效、无障碍兜底、不给高频路径增加阻尼）。

## 二、设计思路索引表

| 主题文件 | 核心内容 | 适用场景 | 关键词 |
|---|---|---|---|
| [references/popup-motion-system.md](references/popup-motion-system.md) | 生产级动效参数体系（`PopupMotion`）、六种高级弹窗（毛玻璃、圆环计数、刻度尺原地展开、照片抽屉、原地 3D 翻面、下拉撕口展开）、六种微交互（完成迸发、联动滚翻、叠卡扇开、圆形扩散、吸附画线、惯性滚轮）与克制/合规护栏 | 弹窗重构、弹窗质感升级、按钮完成反馈、主题/入口转场、会员卡/签到/活动弹窗、Flutter/React/移动端交互抛光 | `popup`, `modal`, `sheet`, `motion`, `animation`, `micro-interaction`, `haptics`, `glassmorphism`, `3d-flip`, `circle-reveal`, `弹窗`, `动效`, `微交互` |
| [references/web-interactions.md](references/web-interactions.md) | 10 个 Web 高级交互（含统一弹性缓动 `cubic-bezier(0.34,1.56,0.64,1)` 与全页单高亮色纪律）：滚动钉住叙事、情境光标、磁吸按钮、图标展开标签、导航悬停指示块、角落扩散悬停、分档拖动条、跟手读数柱状图、悬停跟随预览图、圆形扩散换肤（`View Transitions`），并明确标注 C 端官网与管理后台的适用/禁用边界 | Web 官网/产品展示页交互升级、管理后台悬停/导航/分档滑块/柱状图扫读/换肤抛光 | `web`, `hover`, `scroll`, `sticky`, `cursor`, `magnetic`, `sliding-nav`, `clip-path`, `slider`, `scrubbing-chart`, `view-transitions`, `Web交互`, `悬停`, `滚动叙事`, `跟手读数` |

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
