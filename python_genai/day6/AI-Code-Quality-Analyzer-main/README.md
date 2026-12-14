# AI-Assisted Python Code Quality & Documentation Analyzer
  LINK:   https://aiassistedpythoncodegenerator-tigz4weiwv8nsb4v2b4cuz.streamlit.app/      ||  https://bit.ly/ai-assisted-python

## 1. Project Overview

The AI-Assisted Python Code Quality & Documentation Analyzer is a developer utility that scans Python source files and identifies basic code-quality and documentation issues.

It uses Python's Abstract Syntax Tree (AST) module to inspect source code, calculate metrics, identify missing docstrings and type hints, and generate quality reports.

It also prepares AI prompts for improvement suggestions and unit-test generation.

## 2. Objectives

- Scan one or more Python files.
- Identify missing function and class docstrings.
- Detect missing parameter and return type hints.
- Count functions, classes and imports.
- Identify potentially unused imports.
- Generate code-quality reports.
- Prepare AI-assisted improvement prompts.
- Apply supported recommendations locally and download an improved Python
  file without changing the uploaded original.
- Test functionality using Python unittest.

## 3. Technologies Used

- Python 3.10
- VS Code
- AST module
- File Handling
- OOP
- Logging
- Exception Handling
- unittest
- Git and GitHub
- ChatGPT for AI-assisted suggestions and test generation

## 4. Project Structure

```text
AI_ASSISTED_PYTHON_CODE_GENERATOR/
│
├── app.py
├── main.py
├── config.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── analyzer/
│   ├── file_scanner.py
│   ├── code_metrics.py
│   ├── quality_rules.py
│   ├── recommendation_applier.py
│   └── report_generator.py
│
├── ai_assistant/
│   └── ai_suggestions.py
│
├── sample_files/
│   ├── sample1.py
│   └── sample2.py
│
├── tests/
│   ├── test_analyzer.py
│   ├── test_generated.py
│   └── test_recommendation_applier.py
│
├── reports/
└── logs/
```

## 5. Functional Modules

1. File Scanner: Reads and parses Python source files.
2. Code Metrics: Counts functions, classes, imports and lines.
3. Quality Rules: Detects missing docstrings, type hints and potentially unused imports.
4. Report Generator: Creates text-based quality reports.
5. AI Assistant: Prepares improvement suggestions and prompts for AI-assisted code review and test generation.
6. Recommendation Applier: Uses Python's AST and source locations to add
   missing docstrings and type hints, and remove unused imports. It runs
   locally without an external API or live AI model.
7. Logging: Records application activities and errors.
8. Testing: Validates analyzer functionality and sample-program behaviour.

## 6. How to Run

### Step 1: Clone the repository

```bash
git clone https://github.com/Anuradha654321/AI_ASSISTED_PYTHON_CODE_GENERATOR.git
```

### Step 2: Enter the project directory

```bash
cd AI_ASSISTED_PYTHON_CODE_GENERATOR
```

### Step 3: Create and activate a virtual environment

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

### Step 4: Run the Streamlit dashboard

```bash
python -m streamlit run app.py
```

To run the command-line analyzer instead:

```bash
python main.py
```

### Step 5: Run unit tests

```bash
python -m unittest discover -s tests -v
```

## 7. Expected Outputs

The application generates:

- Code-quality reports.
- AI improvement suggestion files.
- AI prompts for code review and test generation.
- Application log file.
- Separately saved improved Python files from the Streamlit dashboard.
- A plain-text copy of improved source code for easy viewing on Windows.

## 8. Testing

Run the complete test suite with `python -m unittest discover -s tests -v`.

## 9. Team Members
Kanugula Ankitha  Source Code Analysis	Implemented Python file scanning, code metrics, and quality rules to identify missing docstrings, type hints and unused imports.

Vanka Anuradha  AI Assistance & Testing	Implemented AI-assisted improvement prompts, test generation workflow, main application integration and unit testing.

Yashaswini HMReport Generation & Logging	Implemented code-quality report generation, logging, exception handling and project configuration.

## 10. Future Enhancements

- Direct integration with an AI API.
- Automated test-file generation through an AI model.
- HTML-based interactive reports.
- More advanced code-quality rules.
- Cyclomatic complexity analysis.

## 11. Conclusion

The project demonstrates how Python programming concepts, OOP, AST-based source-code analysis, file handling, logging, exception handling and unit testing can be combined to create a practical developer utility.
