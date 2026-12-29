"""Behavioral regression tests. All writes happen in private copies."""

import shutil
import subprocess
import sys
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DESIGN = Path("skills/design-playbook")
ADMIN = Path("skills/admin-design-playbook")
LIB = "scripts/library.py"
READ = str(DESIGN / "scripts/read.py")


class Reading(unittest.TestCase):
    def read(self, *args):
        return subprocess.check_output([sys.executable, "-B", READ, *args], cwd=ROOT, text=True)

    def test_selected_rules(self):
        cases = [
            (
                "kinetic",
                "长按",
                [
                    "95%",
                    "1.15s",
                    "提前松手",
                    "leave/cancel",
                    "Space / Enter",
                    "二次确认弹窗",
                    "mediumImpact",
                    "减少动效",
                    "收藏、保存草稿",
                ],
                "knobGain",
            ),
            (
                "kinetic",
                "旋钮",
                ["abs(raw - snap)", "0.65", "2.2", "sensoryFeedback", "SwiftUI"],
                "holdConfirmSpec",
            ),
            (
                "editorial",
                "五切片",
                [
                    "5 条",
                    "8px",
                    "45ms",
                    "650ms",
                    "移出恢复",
                    "缩略图",
                    "预加载",
                    "键盘",
                    "768px",
                    "reduce",
                    "高频数据录入",
                ],
                "280ms",
            ),
            (
                "editorial",
                "侧面换图",
                ["280ms", "-90°", "420ms", "色带", "7 张", "预加载"],
                "五切片错落展厅与紧凑",
            ),
            ("editorial", "空间叠卡", ["6px", "600ms", "同步退后", "再点恢复"], "620ms"),
            ("kinetic", "翻卡", ["620ms", "保留正反面", "移开", "180ms", "淡切"], "280ms"),
            (
                "mobile-app",
                "滑卡",
                [
                    "30%–35%",
                    "回弹",
                    "递补",
                    "abs(offset)",
                    "高速轻扫",
                    "速度例外",
                    "SwiftUI",
                    "撤回",
                ],
                "heroDetailTiming",
            ),
            (
                "mobile-app",
                "详情",
                ["320–400ms", "80–120ms", "返回", "原位", "空状态", "发现页"],
                "swipeDeckThreshold",
            ),
            (
                "mobile-app",
                "局部露出",
                ["32%", "20%–40%", "5.5cqw", "(A - 2g) / (2 + p)"],
                "heroDetailTiming",
            ),
            (
                "mobile-onboarding",
                "共享元素",
                ["520ms", "90ms", "-8°", "R13", "180ms", "同一核心载体"],
                "heroDetailTiming",
            ),
            (
                "mobile-bottom",
                "中央主操作",
                [
                    "26px",
                    "26",
                    "activeTab",
                    "badgeCounts",
                    "overlayState",
                    "safe-area-inset-bottom",
                    "无障碍",
                ],
                "avatarFocusRing",
            ),
            (
                "prismatic",
                "计时器",
                ["remainingMs", "Math.ceil", "endTimestamp", "暂停", "重启"],
                "hoverVal",
            ),
            ("web", "图标展开", ["48px", "80ms", "focus-visible", "hover: none"], "deltaIndex"),
        ]
        for topic, term, required, excluded in cases:
            with self.subTest(topic=topic, term=term):
                doc = self.read(topic, term)
                self.assertEqual(
                    1,
                    sum(
                        line.startswith("### ") and line[4:6].isdigit() for line in doc.splitlines()
                    ),
                )
                for fact in required:
                    self.assertIn(fact, doc)
                self.assertNotIn(excluded, doc)

    def test_short_reference_and_admin_limits(self):
        self.assertIn("`flipDuration` | `600ms`", self.read("popup", "翻面"))
        icons = self.read("animated", "状态变形")
        for fact in ("3–6", "严禁给表格每一行", "prefers-reduced-motion"):
            self.assertIn(fact, icons)
        admin = (ROOT / ADMIN / "SKILL.md").read_text()
        for fact in ("保留系统光标", "禁止逐行循环", "键盘", "减弱动效"):
            self.assertIn(fact, admin)

    def test_standalone_design_install(self):
        with tempfile.TemporaryDirectory() as tmp:
            skill = Path(tmp) / "design-playbook"
            shutil.copytree(ROOT / DESIGN, skill)
            output = subprocess.check_output(
                [sys.executable, "-I", "-B", "scripts/read.py", "kinetic", "长按"],
                cwd=skill,
                text=True,
            )
            self.assertEqual(self.read("kinetic", "长按"), output)
            (skill / "scripts/read.py").unlink()
            self.assertIn(
                "holdConfirmSpec",
                (skill / "references/kinetic-controls-interactions.md").read_text(),
            )

    def test_unknown_or_ambiguous_query_keeps_full_source(self):
        full = self.read("kinetic")
        self.assertEqual(self.read("kinetic", "长按", "没有这个模式"), full)
        self.assertEqual(self.read("kinetic", "计数"), full)
        selection = self.read("kinetic", "03", "04")
        self.assertIn("holdConfirmSpec", selection)
        self.assertIn("likeFeedbackTiming", selection)
        self.assertNotIn("knobGain", selection)

    def test_role_separation(self):
        nav = (ROOT / "skills/ui-term/references/nav.md").read_text()
        self.assertIn("切换选中项才收起", nav)
        self.assertIn("离开且失焦", nav)
        self.assertIn("280ms–340ms", nav)
        self.assertIn("80ms", nav)
        self.assertIn("aria-label", nav)
        self.assertIn(
            "不随意篡改无关的原始库存数",
            (ROOT / ADMIN / "references/dashboard-layout-patterns.md").read_text(),
        )


class Intake(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        for folder in ("skills", "scripts"):
            shutil.copytree(ROOT / folder, self.root / folder)
        self.file = self.root / DESIGN / "references/kinetic-controls-interactions.md"
        self.draft = self.root / "draft.md"
        self.command = ["add", "kinetic-controls-interactions", str(self.draft)]

    def run_tool(self, *args, ok=True):
        run = subprocess.run(
            [sys.executable, "-B", LIB, *args],
            cwd=self.root,
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(run.returncode == 0, ok, run.stdout + run.stderr)
        return run.stdout + run.stderr

    def test_cross_domain_and_legacy_lookups(self):
        for query, match in [
            ("五切片", "editorial-landing-patterns#09"),
            ("hold-to-confirm", "kinetic-controls-interactions#03"),
            ("快捷操作列", "sidebar-menu-patterns#06"),
            ("悬浮底栏", "ui-term/mobile"),
            ("circle-reveal", "popup-motion-system"),
        ]:
            self.assertIn(match, self.run_tool("find", query))

    def test_duplicate_titles_and_conflicting_values_do_not_overwrite(self):
        before = self.file.read_bytes()
        self.draft.write_text("四态长按确认\n把时长改成 3s")
        self.assertIn("同名", self.run_tool(*self.command, ok=False))
        self.draft.write_text("透明顶栏\n从其他库复制的条目")
        self.assertIn("sidebar-menu-patterns", self.run_tool(*self.command, ok=False))
        self.assertEqual(before, self.file.read_bytes())

    def test_similar_requires_explicit_difference_and_repeat_is_noop(self):
        self.draft.write_text("长按确认按钮\n戴手套时延长等待，松开取消。")
        self.assertIn("相似", self.run_tool(*self.command, ok=False))
        args = self.command + ["--difference", "手套模式延长到 2 秒"]
        self.run_tool(*args)
        first = self.file.read_bytes()
        self.run_tool(*args)
        self.assertEqual(first, self.file.read_bytes())
        self.assertIn("手套模式延长到 2 秒", self.file.read_text())

    def test_renamed_chinese_title_preserves_english_match(self):
        before = self.file.read_bytes()
        for title in ("原位蓄能销毁（Hold to Confirm）", "长触提交 (HOLD-to-confirm)"):
            self.draft.write_text(title + "\n松手时归零，进度走完才提交。")
            self.assertIn(
                "kinetic-controls-interactions#03", self.run_tool(*self.command, ok=False)
            )
        self.assertEqual(before, self.file.read_bytes())

    def test_two_writers_same_body(self):
        entry = self.root / DESIGN / "SKILL.md"
        original_entry = entry.read_bytes()

        def read_effect(query):
            return subprocess.check_output(
                [sys.executable, "-B", READ, "kinetic", query], cwd=self.root, text=True
            ).strip()

        original_hold = read_effect("长按")
        self.draft.write_text("微缩地图定位器\n拖动小地图同步主画布可见范围，松开保持位置。")
        with ThreadPoolExecutor(max_workers=2) as pool:
            calls = [pool.submit(self.run_tool, *self.command) for _ in range(2)]
            for call in calls:
                call.result()
        self.assertEqual(self.file.read_text().count("微缩地图定位器"), 1)
        self.assertEqual(entry.read_bytes(), original_entry)
        self.assertEqual(read_effect("长按"), original_hold)
        self.assertIn("松开保持位置", read_effect("定位器"))
        self.assertNotIn("holdConfirmSpec", read_effect("定位器"))
        self.draft.write_text("换个名字\n拖动小地图同步主画布可见范围，松开保持位置。")
        self.assertIn("未写入", self.run_tool(*self.command))
        self.assertNotIn("换个名字", self.file.read_text())

    def test_new_topic_and_routes(self):
        self.draft.write_text("画布定位器\n鼠标拖动小地图，主画布同步定位。")
        args = [
            "add",
            "canvas-locator",
            str(self.draft),
            "--new",
            "admin-design-playbook",
            "--label",
            "地图与画布",
        ]
        self.run_tool(*args)
        self.run_tool(*args)
        route = (self.root / ADMIN / "SKILL.md").read_text()
        self.assertEqual(1, route.count("references/canvas-locator.md"))
        self.assertIn("canvas-locator#01", self.run_tool("find", "画布定位器"))
        self.assertFalse((self.root / ".git").exists())

    def test_reject_broken_draft_and_links(self):
        before = self.file.read_bytes()
        for text in (
            "测试名称\n[失效链接](absent.md)",
            "测试名称\n| A | B |\n| 0 | 1 | 2 |",
            "未闭合代码块\n```css\ncolor: red",
            "测试名称\n### 88 私自追加第二项\n正文",
        ):
            self.draft.write_text(text)
            self.run_tool(*self.command, ok=False)
            self.assertEqual(before, self.file.read_bytes())
        self.file.unlink()
        self.assertIn("失效链接", self.run_tool("check", ok=False))

    def test_manual_duplicate_detected(self):
        self.file.write_text(self.file.read_text() + "\n### 11 透明顶栏\n\n另一段正文。\n")
        self.assertIn("名称重复", self.run_tool("check", ok=False))

    def test_generated_excerpt_rebuild(self):
        source = self.root / DESIGN / "references/web-interactions.md"
        nav = self.root / "skills/ui-term/references/nav.md"
        new_term = "- 「双击标题返回上级」→ 顶栏快捷返回"
        nav.write_text(nav.read_text() + "\n" + new_term + "\n")
        source.write_text(source.read_text().replace("80ms", "87ms"))
        self.assertIn("refresh", self.run_tool("check", ok=False))
        self.run_tool("refresh")
        self.assertIn(new_term, nav.read_text())
        self.assertIn("ui-term/nav", self.run_tool("find", "双击标题"))
        self.assertIn("87ms", nav.read_text())
        before = nav.read_bytes()
        self.run_tool("refresh")
        self.assertEqual(before, nav.read_bytes())
        nav.write_text(nav.read_text().replace("<!-- end generated -->", ""))
        before = nav.read_bytes()
        self.run_tool("refresh", ok=False)
        self.assertEqual(before, nav.read_bytes())


if __name__ == "__main__":
    unittest.main()
