.PHONY: setup sync index test portable portable-inputs lint typecheck check report manuscript dashboard skills-check
PORTABLE_INPUTS ?= .rikishi/portable-inputs/default
setup: sync
	uv run --locked --no-sync rikishi bootstrap
sync:
	uv sync --locked
index: sync
	uv run --locked --no-sync rikishi index
test: sync portable-inputs
	RIKISHI_PORTABLE_INPUTS="$(abspath $(PORTABLE_INPUTS))" uv run --locked --no-sync pytest --cov=rikishi --cov-report=term-missing --cov-report=json:output/coverage.json --junitxml=output/tests.xml
	uv run --locked --no-sync python scripts/check_coverage.py --output output/coverage-gates.json
portable-inputs: sync
	mkdir -p "$(dir $(PORTABLE_INPUTS))"
	uv run --locked --no-sync python scripts/prepare_portable_inputs.py --output "$(PORTABLE_INPUTS)" --reuse
portable: sync skills-check portable-inputs
	RIKISHI_PORTABLE_INPUTS="$(abspath $(PORTABLE_INPUTS))" uv run --locked --no-sync pytest -m 'not integration'
skills-check: sync
	uv run --locked --no-sync python scripts/sync_skills.py
lint: sync
	uv run --locked --no-sync ruff check src tests scripts typings
typecheck: sync
	uv run --locked --no-sync basedpyright
check: skills-check lint typecheck test
	uv build
report: sync
	uv run --locked --no-sync rikishi report
manuscript: sync
	uv run --locked --no-sync python scripts/render_manuscript.py
dashboard: sync
	uv run --locked --no-sync rikishi dashboard
