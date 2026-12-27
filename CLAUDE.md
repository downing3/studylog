# studylog

Python command-line app that logs study sessions. No runtime dependencies; ask before adding one.

## Commands

- Install: `uv sync`
- All checks: `uv run python scripts/check.py` (must pass before a change is done)
- One test: `uv run pytest tests/test_sessions.py -k <name>`
- Fix formatting: `uv run ruff format .`

## Structure

- Calculations go in `sessions.py`, which never prints, reads files or asks for today's date. Pass `today` in.
- Only `cli.py` prints. Only `storage.py` touches the data file.

## Workflow

- Never commit to `main`. Branch names and commit messages follow CONTRIBUTING.md.
- For a bug, write the failing test first and show it failing before changing the code.
- Keep to the issue at hand. Mention other problems you find instead of fixing them.

## The person you are working with

They are learning software engineering. Explain why, not only what, and name the trade-off when there is a real choice. When they ask for a hint, give a hint, not the solution.
