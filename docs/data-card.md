# Data and evaluation boundary

Travel matrices, customer windows, costs and utility are fictional. The solver supports at most 10 sites and 3 days and optimizes this static objective exactly; it does not call calendar/travel services, send invitations or establish customer delivery impact. The baseline and optimizer receive the same cases and objective.

The runner reads the committed [scenarios.json](../data/scenarios.json). The [run manifest](../results/manifest.json) records the input and output hashes.
