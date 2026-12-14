
import ast


class CodeMetrics:

    def calculate_metrics(self, scan_result: dict) -> dict:

        syntax_tree = scan_result["syntax_tree"]
        source_code = scan_result["source_code"]

        # Count functions and methods
        functions = [
            node for node in ast.walk(syntax_tree)
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
        ]

        # Count classes
        classes = [
            node for node in ast.walk(syntax_tree)
            if isinstance(node, ast.ClassDef)
        ]

        # Count imports
        imports = [
            node for node in ast.walk(syntax_tree)
            if isinstance(node, (ast.Import, ast.ImportFrom))
        ]

        # Count total lines
        total_lines = len(source_code.splitlines())

        # Count non-empty lines
        non_empty_lines = sum(
            1 for line in source_code.splitlines()
            if line.strip()
        )

        # Store metrics
        metrics = {
            "file_name": scan_result["file_path"],
            "total_functions": len(functions),
            "total_classes": len(classes),
            "total_imports": len(imports),
            "total_lines": total_lines,
            "non_empty_lines": non_empty_lines
        }

        return metrics
