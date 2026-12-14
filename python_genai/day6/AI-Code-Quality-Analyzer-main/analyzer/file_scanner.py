import ast 
from pathlib import Path 

class PythonFileScanner:

    def  scan_file(self, file_path: str) -> dict:

        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")

        if path.suffix != ".py":
            raise Valueerror("Only Python files are supported")

        source_code = path.read_text(encoding = "utf-8")

        syntax_tree = ast.parse(source_code, filename=str(path))

        return {
            "file_path": str(path),
            "source_code": source_code,
            "syntax_tree": syntax_tree
        }