---
title: Development
date: 2026-12-28
revised: 2026-12-30
description: Set up a development environment, locally or in the dev container, and run the Make targets.
navigationOrder: 3
enableSyntaxHighlighting: true
---

# Development

[TOC]

## Set up

Set up a development environment with `uv` and GNU Make. `make setup` creates a managed virtual environment with
the runtime and dev dependencies, installs the pre-commit hook and enables commit and tag signing for this clone:

```bash
git clone https://github.com/StefanGreve/midorianki.git
cd midorianki/
make setup
```

Run the application from this environment with `uv run midorianki <args>`.

## Dev container

Alternatively, open the repository in the dev container defined in `.devcontainer/`, which runs `make setup` on
creation. Its virtual environment lives on a named volume, so it never collides with a `.venv` created on the
host. Inside the container, `127.0.0.1` refers to the container itself. To reach AnkiConnect on the host, pass
`--host host.docker.internal` and set AnkiConnect's `webBindAddress` to `0.0.0.0`.

## Make targets

```bash
make lint             # ruff check, and ruff format --check
make build            # sdist and wheel in dist/
make install          # the local source as a global uv tool
make uninstall        # removes the global uv tool
make docs             # this documentation in _docs/
make docs serve=true  # the same, served and opened in the browser
make clean            # removes dist/, _docs/ and the global uv tool
```

`make docs` needs [Gelyn](https://stefangreve.github.io/gelyn/) on your `PATH`.

## Code style

Public functions are documented with
[Google-style docstrings](https://github.com/google/styleguide/blob/gh-pages/pyguide.md#38-comments-and-docstrings).
[`ruff`](https://docs.astral.sh/ruff/) enforces linting (including the docstring convention) and formatting. Its
configuration lives in `pyproject.toml`. A [`prek`](https://prek.j178.dev/) pre-commit hook runs `ruff check` on
the staged Python files. Apply the formatting with `uv run ruff format`.
