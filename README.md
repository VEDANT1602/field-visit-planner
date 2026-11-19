# Field Visit Planner

A high-priority appointment has little value if taking it makes the return trip infeasible. This planner selects visits for two days with appointment windows, travel times, daily costs and a required return to the depot. It uses subset dynamic programming for each day and a second step to prevent duplicate visits across days. [Planner and route replay](core.py)

Across 30 fictional seven-site scenarios, the exact planner scheduled 152 visits worth 1,200 priority points. Highest-priority-first greedy scheduled 119 worth 983. Exact planning improved the objective in 26 scenarios. Both methods face the same budgets and windows, and each returned plan is replayed to check feasibility. [Itineraries](results/plans.json) · [Aggregate scores](results/metrics.json)

The [small-case test](tests/test_planner.py#L17) independently enumerates visit permutations and checks the optimum against the dynamic program. Exactness applies to this bounded static problem, which supports up to ten sites and three days. Cancellations and uncertain travel times would change the scheduling problem.

## Solve the scenarios

Use Python 3.11 to solve the [30 scenarios](data/scenarios.json) and verify the resulting routes.

```bash
python -m unittest discover -s tests -v
python run.py --output runs/local
```

[Data card](docs/data-card.md) · [Run manifest](results/manifest.json) · [Source and contribution notes](docs/provenance.md)
