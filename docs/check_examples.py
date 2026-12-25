#!/usr/bin/env python3
"""Compare the README and docs/ with the source. Standard library only; it imports no package code."""
import ast
import json
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE_METHODS = {"execute", "transcribe", "available_languages"}  # from the STT base class of OPM
# regional tags that open the model table, in order
TAGS = "pt-PT pt-BR es-CO fr-FR it-IT de-DE nl-NL da-DK kab hi-IN bn-IN mwr".split()

errors = []


def check(ok, message):
    if not ok:
        errors.append(message)


def rows(text, header):
    """Cells of the table under the header row that starts with `header`."""
    lines = text.splitlines()
    starts = [i for i, line in enumerate(lines) if line.startswith(header)]
    check(len(starts) == 1, f"expected one table with header {header!r}, found {len(starts)}")
    out = []
    for line in lines[starts[0] + 2:] if starts else []:
        if not line.startswith("|"):
            break
        out.append([cell.strip().replace("`", "") for cell in line.strip("|").split("|")])
    return out


project = tomllib.loads((ROOT / "pyproject.toml").read_text())["project"]
(entry_point, target), = project["entry-points"]["opm.stt"].items()
module, class_name = target.split(":")
source = (ROOT / module / "__init__.py").read_text()
cls = next(n for n in ast.parse(source).body if isinstance(n, ast.ClassDef) and n.name == class_name)
table = next(ast.literal_eval(n.value) for n in cls.body
             if isinstance(n, ast.Assign) and n.targets[0].id == "LANG2MODEL")
methods = {n.name for n in cls.body if isinstance(n, ast.FunctionDef)}
# "lang" is read by the STT base class
keys = set(re.findall(r"self\.config\.get\(\"(\w+)\"\)", source)) | {"lang"}

readme = (ROOT / "README.md").read_text()
models = (ROOT / "docs" / "models.md").read_text()
index = (ROOT / "docs" / "index.md").read_text()
pages = [ROOT / "README.md", *sorted((ROOT / "docs").glob("*.md"))]

# install line
check(f"uv pip install {project['name'].replace('_', '-')} " in readme, "README install line: package name")

# mycroft.conf block and key table
for block in re.findall(r"```json\n(.*?)```", readme, re.S):
    stt = json.loads(block)["stt"]
    check(stt["module"] == entry_point, "README json: module")
    check(set(stt) == {"module", entry_point}, "README json: section name")
    check(set(stt.get(entry_point, {})) <= keys, "README json: unknown config key")
key_rows = rows(readme, "| Key |")
check({r[0] for r in key_rows} == keys, f"README key table: {sorted(r[0] for r in key_rows)} != {sorted(keys)}")
for row in key_rows:
    if row[0] != "lang":
        check(row[1] == "not set", f"README key table: default of {row[0]}")

# model tables
leader = rows(models, "| Language tag |")
check([r[0] for r in leader] == TAGS, "models.md: tag order")
for tag, code, model in leader:
    base = tag.split("-")[0]
    expected = [base, table[base]] if base in table else ["none", "not supported"]
    check([code, model] == expected, f"models.md: row {tag}")
rest = rows(models, "| Code | Default model |")
covered = {t.split("-")[0] for t in TAGS}
check([r[0] for r in rest] == sorted(set(table) - covered), "models.md: codes or code order")
for code, model in rest:
    check(table.get(code) == model, f"models.md: model of {code}")
for row in rows(models, "| Code in the table |"):
    check(row[0] in table, f"models.md: special code {row[0]}")
check(f"for {len(table)} language codes" in index, f"index.md: number of codes is {len(table)}")

# python examples
for page in pages:
    for block in re.findall(r"```python\n(.*?)```", page.read_text(), re.S):
        for node in ast.walk(ast.parse(block)):
            if isinstance(node, ast.ImportFrom) and node.module == module:
                check([a.name for a in node.names] == [class_name], f"{page.name}: import from {module}")
            if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name) and node.value.id == "stt":
                check(node.attr in methods | BASE_METHODS, f"{page.name}: no member {node.attr}")
            if isinstance(node, ast.Call) and getattr(node.func, "id", None) == class_name:
                check({k.value for k in node.args[0].keys} <= keys, f"{page.name}: constructor key")

print(f"compared {len(pages)} pages: entry point {entry_point}, config keys {sorted(keys)}, "
      f"{len(leader)} tag rows, {len(rest)} code rows, {len(table)} codes")
for error in errors:
    print("FAIL", error)
sys.exit(1 if errors else 0)
