
from analyzer.file_scanner import PythonFileScanner
from analyzer.code_metrics import CodeMetrics
from analyzer.quality_rules import QualityRules
from analyzer.report_generator import ReportGenerator
from ai_assistant.ai_suggestions import AISuggestions

from config import SAMPLE_DIR, logger


class CodeQualityAnalyzer:

    def __init__(self):
        self.scanner = PythonFileScanner()
        self.metrics = CodeMetrics()
        self.quality_checker = QualityRules()
        self.reporter = ReportGenerator()
        self.ai_assistant = AISuggestions()

    def analyze_file(self, file_path):

        try:
            logger.info("Starting analysis: %s", file_path)

            # Step 1: Scan the Python file
            scan_result = self.scanner.scan_file(file_path)

            # Step 2: Calculate code metrics
            metrics = self.metrics.calculate_metrics(scan_result)

            # Step 3: Identify quality issues
            issues = self.quality_checker.analyze_quality(scan_result)

            # Step 4: Generate quality report
            report_path = self.reporter.generate_report(
                metrics, issues
            )

            # Step 5: Generate AI suggestions and prompt
            suggestions_path = self.ai_assistant.generate_suggestions(
                scan_result, issues
            )

            logger.info("Analysis completed: %s", file_path)

            print("\n========== ANALYSIS SUMMARY ==========")
            print("File:", file_path)
            print("Functions:", metrics["total_functions"])
            print("Classes:", metrics["total_classes"])
            print("Imports:", metrics["total_imports"])
            print("Quality issues:", len(issues))
            print("Report:", report_path)
            print("AI suggestions:", suggestions_path)
            print("======================================")

        except (FileNotFoundError, ValueError, SyntaxError) as error:
            logger.error("Analysis failed for %s: %s", file_path, error)
            print("Could not analyze file:", error)

        except Exception:
            logger.exception("Unexpected error while analyzing %s", file_path)
            print("An unexpected error occurred. Check logs/analyzer.log")


def main():

    analyzer = CodeQualityAnalyzer()

    # Find all Python files in the sample_files folder
    python_files = list(SAMPLE_DIR.glob("*.py"))

    if not python_files:
        logger.warning("No Python files found in sample_files folder")
        print("No Python files found!")
        return

    # Analyze each Python file
    for file_path in python_files:
        analyzer.analyze_file(str(file_path))


if __name__ == "__main__":
    main()
