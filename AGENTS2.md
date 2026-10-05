# Repository Guide

Repository for AI mathematical-physics exploration, representing one research program that may contain multiple related research units.

## Architecture

* `research/<unit>/`: workspace for one exploration task.

* `sidecar/`: non-authoritative material related to research units.

* `doc/`: documentation related to research units.

* `STATUS.md`: human evaluation of research units; changes require human approval.

## Task Routing

* When initializing a research exploration unit, read `workflow/exploration-initialization.md`.

* When initializing a Lean formalization unit, read `workflow/lean-formalization-initialization.alpha.md`.
