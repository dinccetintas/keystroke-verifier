# Targets are added as the pipeline grows; every target listed here works.
.PHONY: setup data data-external parse-external test lint dev-baseline submission

setup:  ## create the locked environment
	uv sync

data:  ## download the CMU benchmark file and verify its published MD5
	uv run python -m keystroke.data.download cmu

data-external:  ## download Aalto 136M (1.6 GB) and CA-159 (decision 005) and verify their checksums
	uv run python -m keystroke.data.download aalto ca159

parse-external:  ## parse CA-159 and 20,000 seeded Aalto participants; write data card statistics
	uv run python scripts/parse_external.py ca159
	uv run python scripts/parse_external.py aalto --n-users 20000
	uv run python scripts/data_card_stats.py

test:  ## run the test suite
	uv run pytest -q

lint:  ## static checks
	uv run ruff check .
	uv run ruff format --check .

dev-baseline:  ## score the baseline on the 10 development folds and log it
	uv run python scripts/dev_baseline.py

submission:  ## build the submission zip (study/ is excluded via .gitattributes)
	git archive --format=zip --output=keystroke-verifier-submission.zip HEAD
