"""
Mutation testing for src/properties/Property_manager.py (Student ID: 269041622).

Makes one small change (a mutant) at a time in a temporary copy of the project and runs
the 269041622/test suites. The mutant is killed if a test fails. The project is not changed.

Run from the project folder:  python Docs/Measurement/run_mutation.py
Writes Docs/Measurement/mutation_results.csv
"""

import ast
import copy
import csv
import os
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TARGET = Path("src/properties/Property_manager.py")
OUTPUT = Path(__file__).with_name("mutation_results.csv")
WORKERS = 2

COMPARISONS = {
    ast.Lt: ast.LtE, ast.LtE: ast.Lt, ast.Gt: ast.GtE, ast.GtE: ast.Gt,
    ast.Eq: ast.NotEq, ast.NotEq: ast.Eq, ast.In: ast.NotIn, ast.NotIn: ast.In,
    ast.Is: ast.IsNot, ast.IsNot: ast.Is,
}


def mutations(node):
    """Yield (operator name, function that applies the change) for one syntax node."""
    if isinstance(node, ast.Compare):
        for i, op in enumerate(node.ops):
            yield "comparison", lambda n, i=i, op=op: n.ops.__setitem__(i, COMPARISONS[type(op)]())
    elif isinstance(node, ast.BoolOp):
        other = ast.Or if isinstance(node.op, ast.And) else ast.And
        yield "and/or", lambda n: setattr(n, "op", other())
    elif isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.Not):
        yield "remove not", lambda n: setattr(n, "op", ast.UAdd()) or setattr(
            n, "operand", ast.Call(ast.Name("bool", ast.Load()), [n.operand], []))
    elif isinstance(node, ast.Constant) and isinstance(node.value, bool):
        yield "True/False", lambda n: setattr(n, "value", not n.value)
    elif isinstance(node, ast.Constant) and isinstance(node.value, int):
        yield "number + 1", lambda n: setattr(n, "value", n.value + 1)
    elif isinstance(node, ast.Return) and node.value is not None and not (
            isinstance(node.value, ast.Constant) and node.value.value is None):
        yield "return None", lambda n: setattr(n, "value", ast.Constant(None))


def create_mutants(source):
    tree = ast.parse(source)
    mutants = []
    for function in [n for n in tree.body if isinstance(n, ast.FunctionDef)]:
        for node in ast.walk(function):
            for name, change in mutations(node):
                backup = copy.copy(node.__dict__)
                if isinstance(node, ast.Compare):
                    node.ops = list(node.ops)
                before = ast.unparse(node)
                change(node)
                ast.fix_missing_locations(tree)
                mutants.append((function.name, node.lineno, name, before, ast.unparse(tree)))
                node.__dict__.clear()
                node.__dict__.update(backup)
    return mutants


def suite_passes(source):
    with tempfile.TemporaryDirectory() as folder:
        copy_root = Path(folder) / "project"
        copy_root.mkdir()
        for name in ("src", "Data", "269041622"):
            shutil.copytree(ROOT / name, copy_root / name,
                            ignore=shutil.ignore_patterns("__pycache__"))
        shutil.copy(ROOT / "main.py", copy_root)
        (copy_root / TARGET).write_text(source, encoding="utf-8")
        environment = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
        try:
            return subprocess.run(
                [sys.executable, "-m", "pytest", "-x", "-q", "269041622/test"],
                cwd=copy_root, env=environment, capture_output=True, timeout=60,
            ).returncode == 0
        except subprocess.TimeoutExpired:
            return False


def main():
    source = (ROOT / TARGET).read_text(encoding="utf-8")
    if not suite_passes(source):
        sys.exit("The tests must pass on the original code first.")
    mutants = create_mutants(source)
    with ThreadPoolExecutor(WORKERS) as pool:
        survived = list(pool.map(lambda mutant: suite_passes(mutant[4]), mutants))
    with open(OUTPUT, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["function", "line", "operator", "original_code", "result"])
        for mutant, alive in zip(mutants, survived):
            writer.writerow([*mutant[:4], "survived" if alive else "killed"])
    killed = survived.count(False)
    print(f"{killed} of {len(mutants)} mutants killed: {killed / len(mutants):.1%}")


if __name__ == "__main__":
    main()
