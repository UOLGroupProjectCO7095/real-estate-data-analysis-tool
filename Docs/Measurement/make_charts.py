"""
Creates the measurement charts in this folder (Student ID: 269041622).

Run from the project folder:  python Docs/Measurement/make_charts.py

Coverage is measured by running each test folder. The mutation chart uses
mutation_results.csv. EVM, velocity and burndown charts are only drawn once the
matching CSV template has been filled in with the team's own numbers.
"""

import csv
import json
import subprocess
import sys
import tempfile
from collections import Counter
from datetime import date
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
TESTS = ROOT / "269041622" / "test"
BLUE, AQUA, INK, MUTED = "#2a78d6", "#1baf7a", "#0b0b0b", "#52514e"
plt.rcParams.update({
    "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#c3c2b7",
    "text.color": INK, "axes.labelcolor": MUTED, "xtick.color": MUTED, "ytick.color": INK,
    "axes.titlelocation": "left", "axes.titlesize": 12, "savefig.dpi": 150,
})


def read_rows(name):
    """Rows of a CSV file, or [] when the template still has empty cells."""
    with open(HERE / name, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    return rows if all(value for row in rows for value in row.values()) else []


def save(figure, name):
    figure.tight_layout()
    figure.savefig(HERE / name)
    plt.close(figure)
    print("created", name)


def bar_chart(labels, values, text, title, axis_label, name, limit):
    figure, axis = plt.subplots(figsize=(8, 0.4 * len(labels) + 1.3))
    bars = axis.barh(labels[::-1], values[::-1], color=BLUE, height=0.55)
    axis.bar_label(bars, text[::-1], padding=4, color=INK, fontsize=9)
    axis.set(title=title, xlabel=axis_label, xlim=(0, limit))
    axis.tick_params(axis="y", length=0)
    save(figure, name)


def measure(folder):
    """Run one test folder and return its statement and branch coverage."""
    with tempfile.TemporaryDirectory() as temp:
        report = Path(temp) / "coverage.json"
        subprocess.run(
            [sys.executable, "-m", "pytest", str(folder), "-q", "-p", "no:cacheprovider",
             "--cov=src/properties", "--cov-branch", f"--cov-report=json:{report}"],
            cwd=ROOT, check=True, capture_output=True,
        )
        files = json.loads(report.read_text())["files"].values()
    (ROOT / ".coverage").unlink(missing_ok=True)
    totals = Counter()
    for file in files:
        totals.update({k: v for k, v in file["summary"].items() if isinstance(v, int)})
    return (100 * totals["covered_lines"] / totals["num_statements"],
            100 * totals["covered_branches"] / totals["num_branches"])


def coverage_chart():
    folders = [p for group in ("blackbox", "whitebox") for p in sorted((TESTS / group).iterdir())
               if p.is_dir() and p.name != "__pycache__"]
    results = [("All suites", *measure(TESTS))]
    results += [(f.name.replace("_", " ").capitalize(), *measure(f)) for f in folders]
    with open(HERE / "coverage_results.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["suite", "statement_coverage", "branch_coverage"])
        writer.writerows([name, f"{s:.1f}", f"{b:.1f}"] for name, s, b in results)
    bar_chart([r[0] for r in results], [r[2] for r in results], [f"{r[2]:.0f}%" for r in results],
              "Branch coverage of src/properties by test suite", "Branches covered (%)",
              "coverage_chart.png", 110)


def mutation_chart():
    rows = read_rows("mutation_results.csv")
    total = Counter(row["operator"] for row in rows)
    killed = Counter(row["operator"] for row in rows if row["result"] == "killed")
    names = [name for name, _ in total.most_common()]
    bar_chart(names, [killed[n] for n in names], [f"{killed[n]} of {total[n]}" for n in names],
              f"Mutants killed by type of change ({sum(killed.values())} of {len(rows)})",
              "Mutants killed", "mutation_chart.png", max(total.values()) * 1.2)


def evm_chart():
    rows = read_rows("evm.csv")
    if not rows:
        print("evm.csv is not filled in yet")
        return
    figure, axis = plt.subplots(figsize=(8, 4))
    sprints = [f"Sprint {row['sprint']}" for row in rows]
    for column, label, style in (("planned_value", "Planned value", {"color": MUTED, "ls": "--"}),
                                 ("earned_value", "Earned value", {"color": BLUE}),
                                 ("actual_cost", "Actual cost", {"color": AQUA})):
        axis.plot(sprints, [float(r[column]) for r in rows], marker="o", lw=2, label=label, **style)
    axis.set(title="Earned value management (cumulative)", ylim=(0, None))
    axis.legend(frameon=False)
    save(figure, "evm_chart.png")
    for row in rows:
        planned, earned, actual = (float(row[c]) for c in
                                   ("planned_value", "earned_value", "actual_cost"))
        print(f"Sprint {row['sprint']}: SV={earned - planned:g} CV={earned - actual:g} "
              f"SPI={earned / planned:.2f} CPI={earned / actual:.2f}")


def velocity_chart():
    rows = read_rows("velocity.csv")
    if not rows:
        print("velocity.csv is not filled in yet")
        return
    figure, axis = plt.subplots(figsize=(8, 4))
    for offset, column, label, color in ((-0.18, "committed_points", "Committed", BLUE),
                                         (0.18, "completed_points", "Completed", AQUA)):
        bars = axis.bar([i + offset for i in range(len(rows))], [float(r[column]) for r in rows],
                        width=0.33, color=color, label=label)
        axis.bar_label(bars, padding=3)
    axis.set_xticks(range(len(rows)), [f"Sprint {row['sprint']}" for row in rows])
    average = sum(float(r["completed_points"]) for r in rows) / len(rows)
    axis.set(title=f"Velocity (average {average:.1f} points per sprint)", ylabel="Story points")
    axis.margins(y=0.25)
    axis.legend(frameon=False, ncols=2, loc="upper right")
    save(figure, "velocity_chart.png")


def burndown_charts():
    with open(HERE / "burndown.csv", newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for sprint in sorted({row["sprint"] for row in rows}):
        days = [row for row in rows if row["sprint"] == sprint]
        filled = [row for row in days if row["remaining_points"]]
        if not filled or filled[0] is not days[0]:
            print(f"burndown.csv: sprint {sprint} is not filled in yet")
            continue
        dates = [date.fromisoformat(row["date"]) for row in days]
        start = float(days[0]["remaining_points"])
        figure, axis = plt.subplots(figsize=(8, 4))
        axis.plot([dates[0], dates[-1]], [start, 0], color=MUTED, ls="--", label="Ideal")
        axis.plot([date.fromisoformat(row["date"]) for row in filled],
                  [float(row["remaining_points"]) for row in filled],
                  color=BLUE, lw=2, marker="o", label="Remaining")
        axis.set_xticks(dates[::2], [f"{d.day} {d:%b}" for d in dates[::2]])
        axis.set(title=f"Sprint {sprint} burndown", ylabel="Story points", ylim=(0, None))
        axis.legend(frameon=False)
        save(figure, f"burndown_sprint_{sprint}.png")


if __name__ == "__main__":
    coverage_chart()
    mutation_chart()
    evm_chart()
    velocity_chart()
    burndown_charts()
