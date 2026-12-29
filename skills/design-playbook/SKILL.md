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

---

## 三、新视频设计思路一键入库 SOP

当用户说「把这套设计思路保存到 `design-playbook`」「沉淀这个视频的设计思路」或类似指令时，按以下 4 步执行：

1. **定位仓库**：本 Skill 所在目录的根仓库通常位于 `~/develop/repo/my-agent-skills`（若当前通过软链接读取，请解析真实路径 `realpath` 定位到 Git 仓库根目录）。
2. **脱敏提炼**：
   - 剥离具体项目的品牌名、专属品牌 Hex 色值（改为语义色如「品牌主色」「强调色」「表面色」）、业务专有名词和具体代码文件路径；
   - 保留真正可跨项目复用的：**核心理念、具体数值/曲线/比例参数、交互节奏拆解、适用与禁用场景（克制原则）、工程与无障碍护栏**；
   - 参考 [references/_template.md](references/_template.md) 写入 `references/<topic-slug>.md`（英文短横线命名，如 `editorial-grid-rhythm.md`）。
3. **更新索引**：在上方「二、设计思路索引表」追加一行，填好文件名、核心内容、适用场景与中英文关键词。
4. **提交并同步**：
   - 在仓库根目录执行 `git status` 检查变更无误后，提交并推送（如果已配置远端）：
     ```bash
     ./scripts/sync.sh push "feat(design-playbook): add <topic-slug>"
     ```
   - 提醒用户：在其他电脑上运行 `npx skills update -g`（或 `./scripts/sync.sh pull`）即可同步到全部 Agent。
