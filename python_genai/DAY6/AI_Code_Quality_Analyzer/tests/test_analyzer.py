
import unittest
import tempfile
from pathlib import Path

from analyzer.file_scanner import PythonFileScanner
from analyzer.code_metrics import CodeMetrics
from analyzer.quality_rules import QualityRules


class TestCodeQualityAnalyzer(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.file_path = Path(self.temp_dir.name) / "test_sample.py"

        self.file_path.write_text(
            """
import os

class Demo:

    def method(self, value):
        return value

def add(a, b):
    return a + b
""",
            encoding="utf-8"
        )

        self.scanner = PythonFileScanner()
        self.metrics = CodeMetrics()
        self.rules = QualityRules()

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_file_scanning(self):
        result = self.scanner.scan_file(str(self.file_path))

        self.assertIn("source_code", result)
        self.assertIn("syntax_tree", result)

    def test_missing_file(self):
        missing_file = str(self.file_path.parent / "missing.py")

        with self.assertRaises(FileNotFoundError):
            self.scanner.scan_file(missing_file)

    def test_code_metrics(self):
        result = self.scanner.scan_file(str(self.file_path))
        metrics = self.metrics.calculate_metrics(result)

        self.assertEqual(metrics["total_functions"], 2)
        self.assertEqual(metrics["total_classes"], 1)
        self.assertEqual(metrics["total_imports"], 1)

    def test_quality_rules(self):
        result = self.scanner.scan_file(str(self.file_path))
        issues = self.rules.analyze_quality(result)

        self.assertTrue(
            any("missing a docstring" in issue for issue in issues)
        )

        self.assertTrue(
            any("missing a type hint" in issue for issue in issues)
        )

        self.assertTrue(
            any("appears to be unused" in issue for issue in issues)
        )


if __name__ == "__main__":
    unittest.main()
