# Measurement

Measurement records for CO7095. The coverage, mutation and symbolic execution results cover the
Properties module (Member 4, Student ID 269041622). Planning Poker, velocity, burndown and EVM
records track all 36 team user stories across Sprints 1–3.

| File | Contents | State |
|---|---|---|
| `coverage_results.csv`, `coverage_chart.png` | Coverage of `src/properties/` for each test suite | Measured |
| `mutation_results.csv`, `mutation_chart.png` | Every mutant and whether a test detected it | Measured |
| `Symbolic_Execution.md` | Execution trees, path conditions and proofs | Complete |
| `planning_poker_log.csv` | Modified-Fibonacci story-point estimates for all 36 stories (118 pts) | Complete |
| `velocity.csv` | Committed (39/41/38) and merged-to-`main` (0/93/25) story points per sprint | Complete |
| `burndown.csv` | Remaining unmerged story points by verified `main` PR merge milestones | Complete (milestone dates) |
| `evm.csv` | Cumulative PERT planned value (PV) and merged earned value (EV) in hours | PV & EV filled (`actual_cost` left blank where team hours were not logged) |

## Results

| Measure | Result |
|---|---|
| Properties tests | 262 passed, 3 expected failures, 0 failures |
| Statement coverage of `src/properties/` | 100% (270 of 270) |
| Branch coverage of `src/properties/` | 100% (112 of 112) |
| Mutants killed in `Property_manager.py` | 145 of 145 |
| Team Planning Poker scope | 118 story points across 36 stories (mean 39.3 pts/sprint) |
| Team PERT Planned Value / Earned Value | 733.8 PV hours / 733.8 EV hours merged across all 36 stories |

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

## Notes on the sprint measurement CSVs

- **`planning_poker_log.csv`**: 36 stories estimated on the modified Fibonacci scale (`2, 3, 5, 8`),
  totalling 118 points (Data Collection 34, Data Processing 28, Analytics 34, Properties 22).
- **`velocity.csv`**: committed points per sprint (`39, 41, 38`) paired with observed `main` PR merge
  velocity (`0, 93, 25`; average `39.3` points/sprint). Running `make_charts.py` generates
  `velocity_chart.png`.
- **`burndown.csv`**: remaining unmerged story points from `main` PR merge history (`39` across Sprint 1
  branch development, `118 -> 25` across Sprint 2 merges, `25 -> 0` by 30 December in Sprint 3).
  Intermediate mid-wave days are intentionally left blank rather than interpolated. Running
  `make_charts.py` generates `burndown_sprint_1.png`, `burndown_sprint_2.png` and `burndown_sprint_3.png`.
- **`evm.csv`**: cumulative values at the end of each sprint in PERT hours (`PERT days * 7 h/day`).
  `planned_value` (`246.2, 493.5, 733.8`) and `earned_value` (`0.0, 598.5, 733.8`) are derived directly
  from `Docs/PERT-Critical_Path/PERT_Activities.csv` and `main` PR merges. `actual_cost` is left blank
  because individual team time logging began on 17 December 2026 and earlier hours are not fabricated.