
from pathlib import Path


class AISuggestions:

    def generate_suggestions(
        self, scan_result: dict, issues: list
    ) -> str:

        file_name = Path(scan_result["file_path"]).stem

        # Create reports folder
        report_dir = Path("reports")
        report_dir.mkdir(exist_ok=True)

        # Prepare improvement suggestions
        suggestions = [
            "Add descriptive docstrings to functions and classes.",
            "Add type hints for parameters and return values.",
            "Remove unused imports.",
            "Handle edge cases and possible runtime errors.",
            "Write unit tests for important functions."
        ]

        # Save improvement suggestions
        suggestions_path = (
            report_dir / f"ai_suggestions_{file_name}.txt"
        )

        suggestions_content = "CODE IMPROVEMENT SUGGESTIONS\n\n"

        for number, suggestion in enumerate(suggestions, 1):
            suggestions_content += f"{number}. {suggestion}\n"

        suggestions_content += "\nDETECTED ISSUES:\n"

        for issue in issues:
            suggestions_content += f"- {issue}\n"

        suggestions_path.write_text(
            suggestions_content,
            encoding="utf-8"
        )

        # Create prompt for ChatGPT
        ai_prompt = f"""
You are an expert Python developer.

Analyze the following Python source code.

TASKS:
1. Explain the code-quality issues.
2. Suggest improvements.
3. Add missing docstrings and type hints.
4. Identify possible runtime errors.
5. Generate unit tests using unittest.
6. Provide an improved version of the code.

DETECTED ISSUES:
{chr(10).join(issues)}

SOURCE CODE:
{scan_result["source_code"]}
"""

        prompt_path = report_dir / f"ai_prompt_{file_name}.txt"

        prompt_path.write_text(
            ai_prompt,
            encoding="utf-8"
        )

        print(f"AI suggestions saved: {suggestions_path}")
        print(f"AI prompt saved: {prompt_path}")

        return str(suggestions_path)
