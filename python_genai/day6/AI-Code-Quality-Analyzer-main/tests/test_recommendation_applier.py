import ast
import unittest

from analyzer.quality_rules import QualityRules
from analyzer.recommendation_applier import apply_recommendations


class TestRecommendationApplier(unittest.TestCase):

    def test_applies_documentation_type_hints_and_import_removal(self):
        source = (
            "import os, sys\n"
            "\n"
            "class Greeter:\n"
            "    def greet(self, name):\n"
            "        return 'Hello ' + name\n"
            "\n"
            "    @classmethod\n"
            "    def from_name(cls, name):\n"
            "        return cls()\n"
            "\n"
            "def run():\n"
            "    print(sys.version)\n"
            "    return Greeter().greet('Ada')\n"
        )
        recommendations = (
            "Add descriptive docstrings to functions and classes.\n"
            "Add type hints for parameters and return values.\n"
            "Remove unused imports."
        )

        improved = apply_recommendations(source, recommendations)
        tree = ast.parse(improved)
        scan_result = {
            "source_code": improved,
            "syntax_tree": tree
        }

        self.assertNotEqual(improved, source)
        self.assertIn("from typing import Any as _codeiq_Any", improved)
        self.assertNotIn("import os", improved)
        self.assertIn("import sys", improved)
        greeter = next(
            node for node in tree.body if isinstance(node, ast.ClassDef)
        )
        self.assertTrue(ast.get_docstring(greeter))
        self.assertEqual(QualityRules().analyze_quality(scan_result), [])

    def test_annotates_inline_function_and_preserves_valid_syntax(self):
        source = (
            "class Inline: pass\n"
            "def add(a, b): return a + b\n"
        )

        improved = apply_recommendations(
            source,
            "Add docstrings to classes and functions.\n"
            "Add type hints for parameters and return values."
        )

        self.assertIn(
            "def add(a: _codeiq_Any, b: _codeiq_Any) -> _codeiq_Any:",
            improved
        )
        tree = ast.parse(improved)
        self.assertTrue(ast.get_docstring(tree.body[1]))
        self.assertTrue(ast.get_docstring(tree.body[2]))

    def test_rejects_recommendations_without_supported_actions(self):
        with self.assertRaises(ValueError):
            apply_recommendations("value = 1\n", "Write more unit tests.")

    def test_keeps_future_imports_before_generated_typing_import(self):
        source = (
            '"""Module description."""\n'
            "from __future__ import annotations\n"
            "\n"
            "def get_value(value):\n"
            "    return value\n"
        )

        improved = apply_recommendations(
            source,
            "Add type hints for parameters and return values."
        )
        tree = ast.parse(improved)

        self.assertLess(
            improved.index("from __future__ import annotations"),
            improved.index("from typing import Any")
        )
        self.assertEqual(ast.get_docstring(tree), "Module description.")


if __name__ == "__main__":
    unittest.main()
