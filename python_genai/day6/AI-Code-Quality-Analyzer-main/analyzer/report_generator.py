
from pathlib import Path
from datetime import datetime


class ReportGenerator:

    def generate_report(self, metrics: dict, issues: list) -> str:

        report_dir = Path("reports")
        report_dir.mkdir(exist_ok=True)

        file_name = Path(metrics["file_name"]).name
        report_path = report_dir / f"quality_report_{Path(file_name).stem}.txt"

        report_content = f"""
========================================
       PYTHON CODE QUALITY REPORT
========================================

Generated On: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

File Name: {file_name}

--------------- CODE METRICS ------------

Total Functions : {metrics["total_functions"]}
Total Classes   : {metrics["total_classes"]}
Total Imports   : {metrics["total_imports"]}
Total Lines     : {metrics["total_lines"]}
Non-Empty Lines : {metrics["non_empty_lines"]}

--------------- QUALITY ISSUES ----------

Total Issues Found: {len(issues)}

"""

        if issues:
            for number, issue in enumerate(issues, start=1):
                report_content += f"{number}. {issue}\n"
        else:
            report_content += "No quality issues found!\n"

        report_content += """
========================================
             END OF REPORT
========================================
"""

        report_path.write_text(report_content, encoding="utf-8")

        print(f"Report generated successfully: {report_path}")

        return str(report_path)
