---
name: design-playbook
description: 设计或优化 Web、App、小程序、Flutter 的页面、布局、动效与控件，或按要求收录设计拆解。后台结构用 admin-design-playbook，纯术语翻译用 ui-term。
---

# 跨端设计

完整新页面或大改版先明确用户、首屏信息、区块及其用途，复杂页面可写 spec.md。选 1–2 篇匹配资料，说明视觉方向、首屏、用色和核心交互，确认后按骨架 → 素材 → 排版与数据层级 → 样式动效实现。已明确的决定沿用。局部需求只处理目标效果。

项目 DESIGN.md、主题与品牌优先。保留场景、参数单位、正反向状态、联动、反例与无障碍降级。核验关键帧、取消及返回。口语歧义可借助 ui-term，不必串读其他入口。

## 选读

单个效果在本技能目录运行 `python3 scripts/read.py kinetic 长按`（文件名唯一前缀 + 标题关键词或编号，可多选）。先读输出，含共用规则。可用 `--list` 查标题。选型、匹配不清、资料不全或无脚本时直接读对应专题。

- [弹窗、面板、数字、撕口、翻面、完成反馈与转场](references/popup-motion-system.md)
- [Web 滚动、悬停、磁吸、展开按钮、滑块、柱图扫读、换肤](references/web-interactions.md)
- [官网、落地页、滚动重组、叠卡、资料库、侧面换图、五切片](references/editorial-landing-patterns.md)
- [动态图标变形、反馈与空状态](references/animated-icons.md)
- [移动布局、叠卡、局部露出、滚动吸附、滑卡、列表进详情与空态](references/mobile-app-layout-patterns.md)
- [引导页构图、共享元素、固定框架](references/mobile-onboarding-aesthetics.md)
- [小程序与 App 底栏、TabBar、中央发布、工具托盘](references/mobile-bottom-nav-patterns.md)
- [精密拟物、旋钮、弹性标签、长按、点赞、翻牌、翻卡、命令栏、联动、机械按键、矩阵](references/kinetic-controls-interactions.md)
- [暗黑微光、开关、搜索、分块进度、倒计时、步进与评分](references/prismatic-dark-controls.md)

仅明确要求保存时读[入库与查重](references/_intake.md)和[模板](references/_template.md)。先查重，保存只写本地，提交和推送按明确授权执行。
