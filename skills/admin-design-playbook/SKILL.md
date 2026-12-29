---
name: admin-design-playbook
description: 设计或改版管理后台、Dashboard 和 SaaS 控制台的导航、布局、指标、筛选、表格与数据联动，或按要求收录后台设计。纯术语翻译用 ui-term。
---

# 管理后台设计

完整新建或大改版先明确角色、首屏任务与指标、模块和高频动作、真实联动与静态范围。按需读 1–2 篇，选主导航、网格比例与联动状态，确认后按导航网格 → 数据与图表 → 字体与等宽数字 → 主题、状态与微交互实现。沿用已确认决定和项目组件库。局部修改无需重做整套流程。

选型看速查矩阵。已知目标只读对应模式及文末通用规则。不要默认套用宽灰侧栏，不伪造数据与交互，核验筛选、选择、操作后的关联和无关状态。口语歧义可用 ui-term。

- [顶栏与侧栏、当前项展开、竖轨、提示、快捷操作](references/sidebar-menu-patterns.md)
- [看板布局、KPI、网格、图表、筛选与表格联动](references/dashboard-layout-patterns.md)

仅需通用交互时可从已安装的 design-playbook 根目录选读 `references/web-interactions.md`（04–08、10）或 `references/animated-icons.md`。未安装则沿用项目约定。保留系统光标、键盘与减弱动效，避免滚动钉住和高频磁吸，仅素材列表考虑跟随预览。侧栏折叠、换肤、勾选优先线条变形，导出和空状态用一次性反馈，全页限 3–6 个重点，禁止逐行循环。

仅明确要求保存时读[入库与查重](references/_intake.md)和[模板](references/_template.md)。先查重，保存只写本地，提交和推送按明确授权执行。
