

import streamlit as st
import pandas as pd
import ast
from pathlib import Path

from analyzer.code_metrics import CodeMetrics
from analyzer.quality_rules import QualityRules
from analyzer.report_generator import ReportGenerator
from analyzer.recommendation_applier import apply_recommendations
from ai_assistant.ai_suggestions import AISuggestions


# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="CodeIQ | AI Code Quality Analyzer",
    page_icon="🐍",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==================================================
# CUSTOM CSS
# ==================================================

st.markdown("""
<style>

.stApp {
    background-color: #F4F6FC;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

.hero {
    background: linear-gradient(120deg, #111C44, #4935A8, #7654D6);
    padding: 32px;
    border-radius: 18px;
    margin-bottom: 25px;
    color: white;
}

.hero h1 {
    color: white;
    font-size: 36px;
}

.hero p {
    color: #E2E5FF;
    font-size: 16px;
}

.metric-card {
    background: white;
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #E5E7F0;
    box-shadow: 0 4px 14px rgba(30, 40, 90, 0.05);
    min-height: 115px;
}

.metric-label {
    color: #68718B;
    font-size: 14px;
    font-weight: 600;
}

.metric-value {
    color: #242D55;
    font-size: 30px;
    font-weight: 700;
    margin-top: 8px;
}

.section-title {
    color: #202A50;
    font-size: 24px;
    font-weight: 700;
    margin-top: 15px;
    margin-bottom: 15px;
}

div.stButton > button {
    background: linear-gradient(100deg, #4935A8, #7654D6);
    color: white;
    border-radius: 9px;
    border: none;
    font-weight: 600;
    padding: 10px 20px;
}

div.stButton > button:hover {
    background: #34247F;
    color: white;
}

div[data-testid="stFileUploader"] {
    background: white;
    border-radius: 12px;
    padding: 15px;
    border: 1px dashed #A7A0D9;
}

div[data-testid="stSidebar"] {
    background-color: #17213F;
}

div[data-testid="stSidebar"] * {
    color: white;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# SIDEBAR
# ==================================================

with st.sidebar:

    st.markdown("# 🐍 CodeIQ")
    st.caption("Python Code Intelligence Platform")

    st.divider()

    st.markdown("### Navigation")
    st.markdown("📊 Dashboard")
    st.markdown("🔍 Code Analysis")
    st.markdown("🚨 Quality Reports")
    st.markdown("🤖 AI Suggestions")

    st.divider()

    st.markdown("### About")
    st.write(
        "CodeIQ analyzes Python code, detects "
        "quality issues and generates improvement suggestions."
    )

    st.caption("Version 1.0")


# ==================================================
# HEADER
# ==================================================

st.markdown("""
<div class="hero">
    <h1>🐍 CodeIQ Dashboard</h1>
    <p>Analyze. Improve. Build better Python code.</p>
    <p>Intelligent Python Code Quality & Documentation Analyzer</p>
</div>
""", unsafe_allow_html=True)


# ==================================================
# ISSUE CLASSIFICATION
# ==================================================

def classify_issue(issue):

    lower_issue = issue.lower()

    if "docstring" in lower_issue:
        return (
            "Documentation",
            "Medium",
            "Add a meaningful docstring."
        )

    elif "type hint" in lower_issue:
        return (
            "Type Hints",
            "Medium",
            "Add the missing type annotation."
        )

    elif "unused" in lower_issue:
        return (
            "Unused Import",
            "Low",
            "Remove the unused import."
        )

    return (
        "Other",
        "Review",
        "Review this issue."
    )


# ==================================================
# FILE UPLOAD
# ==================================================

st.markdown(
    '<div class="section-title">📂 Upload Your Python File</div>',
    unsafe_allow_html=True
)

upload_col, info_col = st.columns([2, 1])

with upload_col:

    uploaded_file = st.file_uploader(
        "Choose a Python file",
        type=["py"],
        help="Upload a Python source file for quality analysis."
    )

with info_col:

    st.markdown("""
    <div class="metric-card">
        <div class="metric-label">SUPPORTED FORMAT</div>
        <div class="metric-value">.PY</div>
        <p style="color:#68718B;">Python source files</p>
    </div>
    """, unsafe_allow_html=True)


# ==================================================
# ANALYSIS BUTTON
# ==================================================

if uploaded_file is not None:

    st.info(f"Selected file: {uploaded_file.name}")

    if st.button("🔍 Analyze My Code", use_container_width=True):

        st.session_state.pop("improved_results", None)

        try:

            source_code = uploaded_file.getvalue().decode("utf-8")

            syntax_tree = ast.parse(source_code)

            scan_result = {
                "file_path": uploaded_file.name,
                "source_code": source_code,
                "syntax_tree": syntax_tree
            }

            # Initialize analyzer modules

            metrics_calculator = CodeMetrics()
            quality_checker = QualityRules()
            reporter = ReportGenerator()
            ai_assistant = AISuggestions()

            # Calculate metrics

            metrics = metrics_calculator.calculate_metrics(
                scan_result
            )

            # Detect issues

            issues = quality_checker.analyze_quality(
                scan_result
            )

            # Generate reports

            report_path = reporter.generate_report(
                metrics,
                issues
            )

            suggestions_path = ai_assistant.generate_suggestions(
                scan_result,
                issues
            )

            suggestions = Path(suggestions_path).read_text(
                encoding="utf-8"
            )

            report = Path(report_path).read_text(
                encoding="utf-8"
            )

            # Store analysis results

            st.session_state["analysis_results"] = {
                "filename": uploaded_file.name,
                "source_code": source_code,
                "metrics": metrics,
                "issues": issues,
                "suggestions": suggestions,
                "report": report
            }

            st.success("Code analysis completed successfully!")

        except SyntaxError as error:

            st.error(f"Python syntax error: {error}")

        except UnicodeDecodeError:

            st.error("Unable to read this file as UTF-8 text.")

        except Exception as error:

            st.error(f"Analysis failed: {error}")


# ==================================================
# DISPLAY ANALYSIS RESULTS
# ==================================================

if "analysis_results" in st.session_state:

    results = st.session_state["analysis_results"]

    metrics = results["metrics"]
    issues = results["issues"]

    st.divider()

    # ----------------------------------------------
    # METRIC CARDS
    # ----------------------------------------------

    st.markdown(
        '<div class="section-title">📊 Code Metrics Overview</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3, col4 = st.columns(4)

    metric_items = [
        (col1, "FUNCTIONS", metrics["total_functions"], "⚙️"),
        (col2, "CLASSES", metrics["total_classes"], "📦"),
        (col3, "IMPORTS", metrics["total_imports"], "📚"),
        (col4, "QUALITY ISSUES", len(issues), "⚠️")
    ]

    for column, label, value, icon in metric_items:

        with column:

            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">{icon} {label}</div>
                <div class="metric-value">{value}</div>
            </div>
            """, unsafe_allow_html=True)

    st.caption(f"Analyzed file: {results['filename']}")

    st.divider()

    # ----------------------------------------------
    # TABS
    # ----------------------------------------------

    tab1, tab2, tab3, tab4 = st.tabs([
        "🚨 Quality Issues",
        "📈 Analytics",
        "🤖 AI Suggestions",
        "💻 Source Code"
    ])

    # ==============================================
    # TAB 1: QUALITY ISSUES TABLE
    # ==============================================

    with tab1:

        st.subheader("🚨 Quality Issues Analysis")

        if issues:

            issue_data = []

            for number, issue in enumerate(issues, start=1):

                category, priority, recommendation = classify_issue(
                    issue
                )

                issue_data.append({
                    "No.": number,
                    "Category": category,
                    "Detected Issue": issue,
                    "Priority": priority,
                    "Recommendation": recommendation
                })

            issue_df = pd.DataFrame(issue_data)

            st.dataframe(
                issue_df,
                use_container_width=True,
                hide_index=True,
                height=450,
                column_config={
                    "No.": st.column_config.NumberColumn(
                        "No.",
                        width="small"
                    ),
                    "Category": st.column_config.TextColumn(
                        "Category",
                        width="medium"
                    ),
                    "Detected Issue": st.column_config.TextColumn(
                        "Detected Issue",
                        width="large"
                    ),
                    "Priority": st.column_config.TextColumn(
                        "Priority",
                        width="small"
                    ),
                    "Recommendation": st.column_config.TextColumn(
                        "Recommendation",
                        width="large"
                    )
                }
            )

            st.info(
                f"Total quality issues detected: {len(issues)}"
            )

        else:

            st.success("Excellent! No quality issues detected.")


    # ==============================================
    # TAB 2: ANALYTICS
    # ==============================================

    with tab2:

        st.subheader("📈 Quality Analytics")

        if issues:

            issue_data = []

            for issue in issues:

                category, priority, recommendation = classify_issue(
                    issue
                )

                issue_data.append({
                    "Category": category,
                    "Priority": priority
                })

            analytics_df = pd.DataFrame(issue_data)

            category_counts = (
                analytics_df["Category"]
                .value_counts()
                .rename_axis("Category")
                .reset_index(name="Count")
            )

            chart_col, table_col = st.columns(2)

            with chart_col:

                st.markdown("#### Issue Distribution")

                st.bar_chart(
                    category_counts.set_index("Category")
                )

            with table_col:

                st.markdown("#### Category Summary")

                st.dataframe(
                    category_counts,
                    use_container_width=True,
                    hide_index=True
                )

            st.markdown("#### Priority Summary")

            priority_counts = (
                analytics_df["Priority"]
                .value_counts()
                .rename_axis("Priority")
                .reset_index(name="Count")
            )

            st.dataframe(
                priority_counts,
                use_container_width=True,
                hide_index=True
            )

        else:

            st.success("No quality issues available for analytics.")


    # ==============================================
    # TAB 3: AI SUGGESTIONS
    # ==============================================

    with tab3:

        st.subheader("🤖 Code Improvement Suggestions")

        st.info(
            "The current assistant generates predefined suggestions "
            "and an AI prompt. It does not yet connect directly "
            "to an AI model."
        )

        st.text(results["suggestions"])

        st.download_button(
            "📥 Download AI Suggestions",
            data=results["suggestions"],
            file_name=(
                f"ai_suggestions_"
                f"{Path(results['filename']).stem}.txt"
            ),
            mime="text/plain",
            use_container_width=True
        )

    # ==============================================
    # TAB 4: SOURCE CODE
    # ==============================================

    with tab4:

        st.subheader("💻 Uploaded Python Source Code")

        st.code(
            results["source_code"],
            language="python",
            line_numbers=True
        )

    # ==============================================
    # APPLY RECOMMENDATIONS AND DOWNLOAD
    # ==============================================

    st.divider()
    st.markdown(
        '<div class="section-title">✨ Apply Recommendations</div>',
        unsafe_allow_html=True
    )
    st.write(
        "Create a separate improved Python file using the generated "
        "recommendations. Your uploaded original will not be changed."
    )

    if st.button(
        "✨ Apply Recommendations",
        use_container_width=True,
        key="apply_recommendations"
    ):
        st.session_state.pop("improved_results", None)

        try:
            improved_source = apply_recommendations(
                results["source_code"],
                results["suggestions"]
            )

            if improved_source == results["source_code"]:
                st.warning(
                    "No supported changes were needed for this file."
                )
            else:
                improved_filename = (
                    f"improved_{Path(results['filename']).name}"
                )
                improved_scan_result = {
                    "file_path": improved_filename,
                    "source_code": improved_source,
                    "syntax_tree": ast.parse(improved_source)
                }
                improved_metrics = CodeMetrics().calculate_metrics(
                    improved_scan_result
                )
                improved_issues = QualityRules().analyze_quality(
                    improved_scan_result
                )
                improved_path = Path("reports") / improved_filename
                improved_path.parent.mkdir(
                    parents=True,
                    exist_ok=True
                )
                improved_path.write_text(
                    improved_source,
                    encoding="utf-8"
                )

                st.session_state["improved_results"] = {
                    "filename": improved_filename,
                    "source_code": improved_source,
                    "metrics": improved_metrics,
                    "issues": improved_issues,
                    "path": str(improved_path)
                }
                st.success(
                    "Recommendations applied. The original file "
                    "was not modified."
                )

        except (OSError, SyntaxError, ValueError) as error:
            st.error(f"Could not apply recommendations: {error}")

    improved_results = st.session_state.get("improved_results")
    if improved_results:
        st.markdown(
            '<div class="section-title">✅ Improved Code Results</div>',
            unsafe_allow_html=True
        )
        st.caption(
            f"Saved separately as {improved_results['path']}"
        )

        improved_metrics = improved_results["metrics"]
        improved_issues = improved_results["issues"]
        metric_columns = st.columns(4)
        for column, label, value in zip(
            metric_columns,
            ("FUNCTIONS", "CLASSES", "IMPORTS", "QUALITY ISSUES"),
            (
                improved_metrics["total_functions"],
                improved_metrics["total_classes"],
                improved_metrics["total_imports"],
                len(improved_issues)
            )
        ):
            column.metric(label, value)

        st.download_button(
            "📄 Download Improved Code (Text)",
            data=improved_results["source_code"],
            file_name=(
                f"{Path(improved_results['filename']).stem}.txt"
            ),
            mime="text/plain",
            use_container_width=True,
            key="download_improved_text"
        )

        st.caption(
            "The improved Python source downloads as a .txt file so "
            "Windows opens it for viewing instead of running it."
        )

        if improved_issues:
            st.subheader("Updated Quality Issues")
            st.dataframe(
                pd.DataFrame({
                    "Quality Issue": improved_issues
                }),
                use_container_width=True,
                hide_index=True
            )
        else:
            st.success("The improved file has no detected quality issues.")

        st.subheader("Improved Python Source")
        st.code(
            improved_results["source_code"],
            language="python",
            line_numbers=True
        )


    # ==============================================
    # DOWNLOAD REPORTS
    # ==============================================

    st.divider()

    st.markdown(
        '<div class="section-title">📥 Download Your Reports</div>',
        unsafe_allow_html=True
    )

    download_col1, download_col2 = st.columns(2)

    with download_col1:

        st.download_button(
            "📄 Download Quality Report",
            data=results["report"],
            file_name=(
                f"quality_report_"
                f"{Path(results['filename']).stem}.txt"
            ),
            mime="text/plain",
            use_container_width=True
        )

    with download_col2:

        st.download_button(
            "🤖 Download AI Suggestions",
            data=results["suggestions"],
            file_name=(
                f"ai_suggestions_"
                f"{Path(results['filename']).stem}.txt"
            ),
            mime="text/plain",
            use_container_width=True
        )

    st.success("Your CodeIQ analysis dashboard is ready!")


# ==================================================
# EMPTY DASHBOARD
# ==================================================

else:

    st.divider()

    st.markdown(
        '<div class="section-title">✨ Dashboard Features</div>',
        unsafe_allow_html=True
    )

    feature1, feature2, feature3 = st.columns(3)

    with feature1:

        st.markdown("### 📊 Code Metrics")
        st.write(
            "Measure functions, classes and imports."
        )

    with feature2:

        st.markdown("### 🚨 Quality Detection")
        st.write(
            "Identify missing documentation, type hints "
            "and unused imports."
        )

    with feature3:

        st.markdown("### 🤖 Improvements")
        st.write(
            "View suggestions and download quality reports."
        )

    st.info(
        "Upload a Python file above to start your analysis."
    )
