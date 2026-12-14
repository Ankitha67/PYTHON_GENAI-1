
import ast


class QualityRules:

    def analyze_quality(self, scan_result: dict) -> list:

        tree = scan_result["syntax_tree"]
        issues = []
        imported_names = {}

        # Check functions and classes
        for node in ast.walk(tree):

            # Check function docstrings and type hints
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):

                if ast.get_docstring(node) is None:
                    issues.append(
                        f"Function '{node.name}' is missing a docstring"
                    )

                # Check parameter type hints
                for arg in node.args.args:
                    if arg.arg != "self" and arg.annotation is None:
                        issues.append(
                            f"Parameter '{arg.arg}' in function "
                            f"'{node.name}' is missing a type hint"
                        )

                # Check return type hint
                if node.returns is None:
                    issues.append(
                        f"Function '{node.name}' is missing a return type hint"
                    )

            # Check class docstrings
            elif isinstance(node, ast.ClassDef):

                if ast.get_docstring(node) is None:
                    issues.append(
                        f"Class '{node.name}' is missing a docstring"
                    )

            # Collect imported names
            elif isinstance(node, ast.Import):

                for alias in node.names:
                    name = alias.asname or alias.name.split(".")[0]
                    imported_names[name] = node.lineno

            elif isinstance(node, ast.ImportFrom):

                for alias in node.names:
                    name = alias.asname or alias.name
                    imported_names[name] = node.lineno

        # Check for unused imports
        source_code = scan_result["source_code"]

        for name in imported_names:

            if not any(
                isinstance(node, ast.Name) and node.id == name
                and isinstance(node.ctx, ast.Load)
                for node in ast.walk(tree)
            ):
                issues.append(
                    f"Import '{name}' appears to be unused"
                )

        return issues
