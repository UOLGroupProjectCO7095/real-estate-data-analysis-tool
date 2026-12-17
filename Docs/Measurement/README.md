# Measurement

Measurement records for CO7095. The coverage, mutation and symbolic execution results cover the
Properties module (Member 4, Student ID 269041622).

| File | Contents | State |
|---|---|---|
| `coverage_results.csv`, `coverage_chart.png` | Coverage of `src/properties/` for each test suite | Measured |
| `mutation_results.csv`, `mutation_chart.png` | Every mutant and whether a test detected it | Measured |
| `Symbolic_Execution.md` | Execution trees, path conditions and proofs | Complete |
| `evm.csv` | Planned value, earned value and actual cost per sprint | **Template: the team must fill it in** |
| `velocity.csv` | Committed and completed story points per sprint | **Template: the team must fill it in** |
| `burndown.csv` | Story points remaining at the end of each day | **Template: the team must fill it in** |

## Results

| Measure | Result |
|---|---|
| Properties tests | 260 passed, 3 expected failures, 0 failures |
| Statement coverage of `src/properties/` | 100% (263 of 263) |
| Branch coverage of `src/properties/` | 100% (108 of 108) |
| Mutants killed in `Property_manager.py` | 142 of 142 |

![Branch coverage by test suite](coverage_chart.png)

The statement and branch suites each reach 100% on their own. The other suites have a different aim,
so they cover less: the symbolic and concolic suites, for example, only target three functions.

![Mutants killed by type of change](mutation_chart.png)

The mutation script makes six kinds of change (comparisons, and/or, not, True/False, whole numbers and
return values). It does not change text, calculations or `property_menu.py`, so 100% here does not mean
that every possible fault would be found. The first run left one mutant alive in `compare_properties`,
and a test that compares two different property types was added to detect it.

## Update the results

Run from the project folder:

```
python Docs/Measurement/run_mutation.py
python Docs/Measurement/make_charts.py
```

## Fill in the templates

Use the numbers from the team's own sprint board and time records. The sprint dates follow the plan in
`Docs/PERT-Critical_Path/`. When a file is filled in, `make_charts.py` draws its chart.

- **`evm.csv`**: cumulative values at the end of each sprint, all in the same unit (for example hours).
  Schedule variance SV = EV - PV, cost variance CV = EV - AC, SPI = EV / PV, CPI = EV / AC.
- **`velocity.csv`**: velocity is the average number of completed points per sprint.
- **`burndown.csv`**: the first row of each sprint is the total number of points at the start. Future
  days can stay empty.
