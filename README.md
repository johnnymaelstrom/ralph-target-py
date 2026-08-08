# ralph-target-py

Synthetic target repository for the [Ralph loop](https://github.com/johnnymaelstrom/loop_engineering) – an unattended agentic-coding harness.

**This repo exists to be edited by an autonomous agent.** Its `main` branch may be reset, force-pushed, or otherwise rewritten during proof-of-concept and validation runs. Do not rely on its history. Do not use it for anything real.

## Layout

- `src/ralph_target/` – Python package the agent extends.
- `tests/` – pytest suite. The agent adds tests alongside its implementation changes.
- `.github/workflows/ci.yml` – runs `pytest`, `ruff`, and `mypy` on every pull request against `main`.

## Local checks

Match what CI runs:

```sh
uv sync --extra dev
uv run pytest
uv run ruff check .
uv run mypy
```

## Seed work

Open issues labelled `ready-for-agent` are the queue Ralph pulls from. Each one is a small, self-contained "add function X with tests" task.
