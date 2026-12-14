import ast
import io
import json
import tokenize


def apply_recommendations(source_code: str, recommendations: str) -> str:
    """Apply supported, deterministic recommendations to Python source."""
    tree = ast.parse(source_code)
    recommendation_text = recommendations.lower()
    add_docstrings = "docstring" in recommendation_text
    add_type_hints = (
        "type hint" in recommendation_text
        or "type annotation" in recommendation_text
    )
    remove_unused_imports = "unused import" in recommendation_text

    if not any((add_docstrings, add_type_hints, remove_unused_imports)):
        raise ValueError("No supported recommendations were found.")

    edits = []
    newline = "\r\n" if "\r\n" in source_code else "\n"

    if add_docstrings:
        for node in ast.walk(tree):
            if not isinstance(
                node,
                (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)
            ) or ast.get_docstring(node) is not None or not node.body:
                continue

            first_statement = node.body[0]
            docstring = (
                _class_docstring(node.name)
                if isinstance(node, ast.ClassDef)
                else _function_docstring(node.name)
            )
            statement_offset = _source_offset(
                source_code,
                first_statement.lineno,
                first_statement.col_offset
            )

            if first_statement.lineno == node.lineno:
                colon_offset = (
                    _class_colon_offset(source_code, node)
                    if isinstance(node, ast.ClassDef)
                    else _suite_colon_offset(source_code, node)
                )
                line = source_code.splitlines()[node.lineno - 1]
                indentation = line[:len(line) - len(line.lstrip())] + "    "
                edits.append((
                    colon_offset,
                    statement_offset,
                    f"{newline}{indentation}{_quoted(docstring)}"
                    f"{newline}{indentation}"
                ))
            else:
                line_start = _line_offset(source_code, first_statement.lineno)
                line = source_code.splitlines()[first_statement.lineno - 1]
                indentation = line[:len(line) - len(line.lstrip())]
                edits.append((
                    line_start,
                    line_start,
                    f"{indentation}{_quoted(docstring)}{newline}"
                ))

    if add_type_hints:
        functions = [
            node for node in ast.walk(tree)
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
        ]
        missing_parameters = []
        missing_returns = []

        for node in functions:
            arguments = (
                list(node.args.posonlyargs)
                + list(node.args.args)
                + list(node.args.kwonlyargs)
            )
            if node.args.vararg is not None:
                arguments.append(node.args.vararg)
            if node.args.kwarg is not None:
                arguments.append(node.args.kwarg)

            for argument in arguments:
                if argument.arg != "self" and argument.annotation is None:
                    missing_parameters.append(argument)

            if node.returns is None:
                missing_returns.append(node)

        if missing_parameters or missing_returns:
            type_alias = _available_type_alias(tree)
            for argument in missing_parameters:
                end_offset = _source_offset(
                    source_code,
                    argument.end_lineno,
                    argument.end_col_offset
                )
                edits.append((end_offset, end_offset, f": {type_alias}"))

            for node in missing_returns:
                close_offset = _signature_close_offset(source_code, node)
                edits.append((
                    close_offset,
                    close_offset,
                    f" -> {type_alias}"
                ))

            import_offset = _typing_import_offset(source_code, tree)
            import_line = f"from typing import Any as {type_alias}"
            prefix = (
                newline
                if import_offset > 0
                and source_code[import_offset - 1] not in "\r\n"
                else ""
            )
            edits.append((
                import_offset,
                import_offset,
                f"{prefix}{import_line}{newline}"
            ))

    if remove_unused_imports:
        loaded_names = {
            node.id for node in ast.walk(tree)
            if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Load)
        }

        for node in ast.walk(tree):
            if not isinstance(node, (ast.Import, ast.ImportFrom)):
                continue

            retained_aliases = [
                alias for alias in node.names
                if alias.name == "*"
                or (alias.asname or (
                    alias.name.split(".")[0]
                    if isinstance(node, ast.Import)
                    else alias.name
                )) in loaded_names
            ]
            if len(retained_aliases) == len(node.names):
                continue

            start_offset = _line_offset(source_code, node.lineno)
            end_line_start = _line_offset(source_code, node.end_lineno + 1)
            if end_line_start == -1:
                end_offset = len(source_code)
            else:
                end_offset = end_line_start

            node_start = _source_offset(
                source_code, node.lineno, node.col_offset
            )
            node_end = _source_offset(
                source_code, node.end_lineno, node.end_col_offset
            )
            if source_code[start_offset:node_start].strip():
                continue

            trailing = source_code[node_end:end_offset]
            comment_index = trailing.find("#")
            comment = (
                trailing[comment_index:].strip()
                if comment_index >= 0 else ""
            )
            if ";" in (
                trailing[:comment_index]
                if comment_index >= 0 else trailing
            ):
                continue
            indentation = source_code[start_offset:node_start]

            if retained_aliases:
                if isinstance(node, ast.Import):
                    replacement_node = ast.Import(names=retained_aliases)
                else:
                    replacement_node = ast.ImportFrom(
                        module=node.module,
                        names=retained_aliases,
                        level=node.level
                    )
                replacement = indentation + ast.unparse(replacement_node)
                if comment:
                    replacement += f"  {comment}"
                if end_offset > 0 and source_code[end_offset - 1] in "\r\n":
                    replacement += newline
            else:
                replacement = (
                    f"{indentation}{comment}{newline}"
                    if comment else ""
                )

            edits.append((start_offset, end_offset, replacement))

    result = source_code
    for start, end, replacement in sorted(
        edits, key=lambda edit: (edit[0], edit[1]), reverse=True
    ):
        result = result[:start] + replacement + result[end:]

    ast.parse(result)
    return result


def _function_docstring(name: str) -> str:
    words = _readable_name(name)
    if name.startswith(("get_", "fetch_", "load_", "find_")):
        return f"Return {words}."
    if name.startswith(("is_", "has_", "can_")):
        return f"Check whether {words}."
    if name.startswith(("calculate_", "compute_")):
        return f"Calculate {words}."
    return f"Describe the purpose of {words}."


def _class_docstring(name: str) -> str:
    return f"Represent {_readable_name(name)} objects."


def _readable_name(name: str) -> str:
    words = []
    for character in name:
        if character.isupper() and words and words[-1] != " ":
            words.append(" ")
        words.append(character.lower())
    return "".join(words).replace("_", " ").strip()


def _quoted(text: str) -> str:
    return json.dumps(text, ensure_ascii=True)


def _line_offset(source_code: str, line_number: int) -> int:
    lines = source_code.splitlines(keepends=True)
    if line_number == len(lines) + 1:
        return len(source_code)
    if line_number < 1 or line_number > len(lines):
        return -1
    return sum(len(line) for line in lines[:line_number - 1])


def _source_offset(source_code: str, line_number: int, byte_column: int) -> int:
    line_start = _line_offset(source_code, line_number)
    line = source_code.splitlines(keepends=True)[line_number - 1]
    character_column = len(line.encode("utf-8")[:byte_column].decode("utf-8"))
    return line_start + character_column


def _available_type_alias(tree: ast.Module) -> str:
    names = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Name):
            names.add(node.id)
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            names.add(node.name)
        elif isinstance(node, ast.arg):
            names.add(node.arg)
        elif isinstance(node, ast.alias):
            names.add(node.asname or node.name.split(".")[0])

    alias = "_codeiq_Any"
    suffix = 2
    while alias in names:
        alias = f"_codeiq_Any{suffix}"
        suffix += 1
    return alias


def _typing_import_offset(source_code: str, tree: ast.Module) -> int:
    body = list(tree.body)
    after_line = 0
    index = 0

    if body and isinstance(body[0], ast.Expr) and isinstance(
        body[0].value, (ast.Constant, ast.Str)
    ) and isinstance(ast.literal_eval(body[0].value), str):
        after_line = body[0].end_lineno
        index = 1

    while index < len(body):
        node = body[index]
        if not (
            isinstance(node, ast.ImportFrom)
            and node.module == "__future__"
        ):
            break
        after_line = node.end_lineno
        index += 1

    return _line_offset(source_code, after_line + 1)


def _tokens(source_code: str):
    return list(tokenize.generate_tokens(io.StringIO(source_code).readline))


def _function_header_tokens(source_code: str, node):
    tokens = _tokens(source_code)
    for index, token in enumerate(tokens):
        if (
            token.type == tokenize.NAME
            and token.string == "def"
            and token.start[0] == node.lineno
        ):
            name_index = index + 1
            while name_index < len(tokens) and tokens[name_index].type in (
                tokenize.NL, tokenize.COMMENT
            ):
                name_index += 1
            if (
                name_index < len(tokens)
                and tokens[name_index].type == tokenize.NAME
                and tokens[name_index].string == node.name
            ):
                open_index = name_index + 1
                while open_index < len(tokens) and tokens[open_index].string != "(":
                    open_index += 1
                depth = 0
                for closing_index in range(open_index, len(tokens)):
                    if tokens[closing_index].string == "(":
                        depth += 1
                    elif tokens[closing_index].string == ")":
                        depth -= 1
                        if depth == 0:
                            return tokens, closing_index
    raise ValueError(f"Unable to locate the signature for function '{node.name}'.")


def _signature_close_offset(source_code: str, node) -> int:
    tokens, closing_index = _function_header_tokens(source_code, node)
    closing_token = tokens[closing_index]
    return _line_offset(source_code, closing_token.end[0]) + closing_token.end[1]


def _suite_colon_offset(source_code: str, node) -> int:
    tokens, closing_index = _function_header_tokens(source_code, node)
    for token in tokens[closing_index + 1:]:
        if token.string == ":":
            return _line_offset(source_code, token.end[0]) + token.end[1]
    raise ValueError(f"Unable to locate the body for '{node.name}'.")


def _class_colon_offset(source_code: str, node: ast.ClassDef) -> int:
    tokens = _tokens(source_code)
    for index, token in enumerate(tokens):
        if (
            token.type == tokenize.NAME
            and token.string == "class"
            and token.start[0] == node.lineno
            and index + 1 < len(tokens)
            and tokens[index + 1].string == node.name
        ):
            depth = 0
            for header_token in tokens[index + 2:]:
                if header_token.string in ("(", "[", "{"):
                    depth += 1
                elif header_token.string in (")", "]", "}"):
                    depth -= 1
                elif header_token.string == ":" and depth == 0:
                    return (
                        _line_offset(source_code, header_token.end[0])
                        + header_token.end[1]
                    )
    raise ValueError(f"Unable to locate the body for class '{node.name}'.")
