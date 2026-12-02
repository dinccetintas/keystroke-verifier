# Targets are added as the pipeline grows; every target listed here works.
.PHONY: setup data test lint submission

setup:  ## create the locked environment
	uv sync

data:  ## download the CMU benchmark file and verify its published MD5
	uv run python -m keystroke.data.download

test:  ## run the test suite
	uv run pytest -q

lint:  ## static checks
	uv run ruff check .
	uv run ruff format --check .

submission:  ## build the submission zip (study/ is excluded via .gitattributes)
	git archive --format=zip --output=keystroke-verifier-submission.zip HEAD
