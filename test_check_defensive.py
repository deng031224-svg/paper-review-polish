import importlib.util
import pathlib
import subprocess
import sys
import unittest

SCRIPT = pathlib.Path(__file__).resolve().parents[1] / ".agents/skills/paper-review-polish/scripts/check_defensive.py"
spec = importlib.util.spec_from_file_location("check_defensive", SCRIPT)
checker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checker)


class WritingGuardTest(unittest.TestCase):
    def test_flags_chinese_rhetoric_with_original_position(self):
        self.assertEqual(list(checker.scan("共种后根干重变化。\n但尚不能判定因果。")), [(2, 1, "但尚不能判定")])

    def test_multiple_english_hits(self):
        text = "We cannot rule out transport. These results should be interpreted with caution."
        self.assertEqual([v[2] for v in checker.scan(text)], ["cannot rule out", "should be interpreted with caution"])

    def test_accepts_null_outcomes_and_uncertainty(self):
        text = "根长差异未达统计显著，95%置信区间较宽。\n土壤 pH 与回接后菌数呈正相关。"
        self.assertEqual(list(checker.scan(text)), [])

    def test_ignores_fenced_examples_and_bibliography_but_resumes(self):
        text = "```text\n不能排除\n```\n## 参考文献\n某文标题：尚不足以证明\n## 附录\n尚不能判定。"
        self.assertEqual(list(checker.scan(text)), [(7, 1, "尚不能判定")])

    def test_cli_reports_status_and_does_not_edit(self):
        result = subprocess.run([sys.executable, str(SCRIPT), "-"], input="但尚不能判定。\n", text=True, capture_output=True)
        self.assertEqual(result.returncode, 1)
        self.assertIn("1:1:", result.stdout)

    def test_cli_distinguishes_read_error(self):
        p = subprocess.run([sys.executable, str(SCRIPT), str(SCRIPT.parent / "_not_a_manuscript_")], text=True, capture_output=True)
        self.assertEqual(p.returncode, 2)

    def test_does_not_flag_positive_next_step(self):
        text = "后续可比较原始化合物和微生物转化产物，并设置同浓度对照。"
        self.assertEqual(list(checker.scan(text)), [])
