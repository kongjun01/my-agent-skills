# my-agent-skills

在 Codex、Claude Code 和 Antigravity 之间共享个人设计经验。现有三套技能可以单独使用。

| 需要做什么 | 从哪里开始 |
|---|---|
| 把口语描述翻译成中英文术语或交付指令 | [ui-term](skills/ui-term/SKILL.md) 按类别查词，默认只翻译 |
| 做网页、App、小程序、控件或动效 | [design-playbook](skills/design-playbook/SKILL.md) 选专题或单个效果 |
| 做管理后台、菜单、看板与数据联动 | [admin-design-playbook](skills/admin-design-playbook/SKILL.md) 先看选型矩阵和数据边界 |

普通设计无需读入库流程。新案例先复用同一专题。只有可独立触发、独立执行的完整方法才考虑另建技能。

## 按效果读取

以下命令在仓库根目录运行，日常脚本只需 Python 3.9+。设计库单独安装后，可在该技能目录运行同一个 `scripts/read.py`。

```bash
python3 skills/design-playbook/scripts/read.py kinetic --list
python3 skills/design-playbook/scripts/read.py kinetic 长按
python3 skills/design-playbook/scripts/read.py mobile-app 03 04
python3 skills/design-playbook/scripts/read.py editorial 五切片
```

专题名可用唯一前缀。编号或标题关键词唯一匹配时，返回效果全文和通用规则。任何一个效果不确定，整篇返回。选型、资料不完整或没有 Python 时直接打开入口链接里的 Markdown。后台专题可按标题查阅，保留文末工程限制。

## 保存与自动查重

可以直接告诉 Agent「把这段视频中的设计思路脱敏，查重后保存到设计库」。[入库流程](skills/design-playbook/references/_intake.md)只在要求保存时读取。仅保存时停在本地。

维护工具在源码仓根目录，适用于 macOS / Linux。按[通用模板](skills/design-playbook/references/_template.md)或[后台模板](skills/admin-design-playbook/references/_template.md)写草稿。每份草稿只写一个可独立验收的效果，首行写名称，可附英文术语。下面以仓库外的 `/tmp/idea.md` 为例。

```bash
python3 scripts/library.py find '长按确认'
python3 scripts/library.py find 'hold-to-confirm'
python3 scripts/library.py add kinetic-controls-interactions /tmp/idea.md
```

- `add` 写前自动查两个设计库和术语词表。同正文跳过，同名异文拒绝覆盖。近似项会列出候选并暂停写入。核对后，只有确属独立模式才追加 `--difference '与原模式在触发和结束状态上的具体区别'`。
- 换说法补原条别名，同一效果补参数、来源和具名变体。新旧说法冲突时保留原条件，写明分歧。相似度只能辅助判断，完全换词的描述需要再按行为查找。
- 新建专题可运行 `python3 scripts/library.py add canvas-tools /tmp/idea.md --new admin-design-playbook --label '画布定位工具'`。脚本分配编号并补一条入口链接。已有专题增加模式无需扩写入口。
- 手工修改 Markdown 不会触发 `add`。编号标题使用 `### 01 名称（English Term）`，保留原编号，正文小节用四级标题。先查候选，修改后再跑 `check`。
- 导航词典摘录取自后台菜单 02 与 Web 交互 04。两套入库说明共用通用设计库的原文。修改来源后执行 `python3 scripts/library.py refresh`。旧索引的检索词保留在 `scripts/keywords.txt`。

## 检查与复算

```bash
python3 scripts/library.py check
python3 -B -m unittest discover -s evals -v
git diff --check
git status -sb
uv run --with tiktoken==0.14.0 python evals/measure.py
```

`check` 检查重名、重复正文、编号、入口、相对链接、表格列数和生成内容。写入测试在临时副本运行。最后一条为可选复算，需要基线提交 `531b562`，首次可能需要下载依赖和词表。按相同的 9 个独立请求统计各自的入口、词表、整篇专题或脚本输出。每个文件或输出单独以 `o200k_base` 计数，未计系统提示、工具封装、对话、生成或缓存。旧原文可通过 `git show 531b562:skills/design-playbook/references/kinetic-controls-interactions.md` 等路径查阅。

## 安装与多机同步

常用设备可以从 Git 安装。需要经常保存设计时，推荐源码仓与软链接，以便直接运行查重工具。

```bash
# 全局安装或更新
npx skills add git@github.com:kongjun01/my-agent-skills.git -g -y
npx skills update -g

# 或克隆并挂载到 ~/.gemini/config/skills、~/.codex/skills、~/.claude/skills
git clone -b master git@github.com:kongjun01/my-agent-skills.git ~/develop/repo/my-agent-skills
cd ~/develop/repo/my-agent-skills
./scripts/sync.sh link
./scripts/sync.sh status

# 其他设备有源码仓时拉取已推送的更新
./scripts/sync.sh pull
```

提交与推送分别按明确授权处理。只有两者均获授权、逐个核对差异且目标文件没有无关改动时才用 `./scripts/sync.sh push "提交说明" 文件路径...`。需列出每个相关文件，包括新路由或生成内容。该命令会检查资料库、所选文件的暂存状态及未推送提交。
