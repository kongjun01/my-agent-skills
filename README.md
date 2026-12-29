# my-agent-skills

跨电脑、跨 Agent（Antigravity / Codex / Claude Code）的个人设计思路与 Skill 共享仓库。

## 目录结构

```text
my-agent-skills/
├── README.md
├── scripts/
│   └── sync.sh                                  # 本地软链与同步兜底脚本
└── skills/
    └── design-playbook/                         # 总控设计思路库（只占 1 个 Skill 槽位）
        ├── SKILL.md                             # 索引路由 + 新视频一键入库 SOP
        └── references/
            ├── _template.md                     # 新视频拆解标准模板
            └── popup-motion-system.md           # 六种高级弹窗 + 六种微交互规范
```

> **混合组织原则**：
> - 零散或专题型的视频拆解（动效、弹窗、排版、布局、微交互等）统一放入 `skills/design-playbook/references/`，靠 `SKILL.md` 索引按需读取，避免 Skill 列表膨胀。
> - 成体系的完整视觉方法论，可直接在 `skills/<style-name>/SKILL.md` 独立建 Skill。

## 3 台 macOS 电脑安装与同步

### 方式 A：使用 `npx skills` CLI（推荐）

先将本仓库推到你的 GitHub 私有仓库（如 `git@github.com:<username>/my-agent-skills.git`），然后在每台电脑执行：

```bash
# 首次安装到全局（自动覆盖 Antigravity / Codex / Claude Code）
npx skills add git@github.com:<username>/my-agent-skills.git -g -y

# 日常在其他电脑拉取最新设计思路
npx skills update -g
```

### 方式 B：Git Clone + 软链接脚本（改完即时生效，推荐给常写入的主开发机）

```bash
git clone git@github.com:<username>/my-agent-skills.git ~/develop/repo/my-agent-skills
cd ~/develop/repo/my-agent-skills

# 首次挂载软链到 ~/.gemini/config/skills、~/.codex/skills、~/.claude/skills
./scripts/sync.sh link

# 其他电脑一键拉取更新并确保软链完整
./scripts/sync.sh pull

# 本机新增或修改设计思路后一键提交并推送
./scripts/sync.sh push "feat(design): add <topic> playbook"
```

## 日常新增视频设计思路

在任意电脑、任意 Agent 分析完别人的设计视频后，直接对 Agent 说：

> 「把这套设计思路脱敏提炼，保存到 `design-playbook` 并推送」

Agent 会按照 `skills/design-playbook/SKILL.md` 中的 SOP 自动完成：
1. 剥离项目专属色值、品牌名与具体文件路径；
2. 按 `references/_template.md` 写入 `references/<slug>.md`；
3. 更新 `SKILL.md` 中的索引表；
4. `git commit && git push`。
