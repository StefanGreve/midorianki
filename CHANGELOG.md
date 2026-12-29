# Changelog

## Version 4.1.0 (29 Dec 2026)

### Added

- Releases are now published on [PyPI](https://pypi.org/project/midorianki/). Install the application with
  `uv tool install midorianki`.
- A `MIDORIANKI_ENABLE_FILELOGGER` environment variable. Set it to `1` to write detailed records to
  `midorianki.log`; when unset, no log file is written.
- A documentation site at <https://stefangreve.github.io/midorianki/>, built with
  [Gelyn](https://stefangreve.github.io/gelyn/), with pages for usage, configuration and development.
- `convert` logs the deck ID and the note type ID at debug level, which only the file logger records.
- A dev container in `.devcontainer/` with `uv`, and a `Makefile` with `setup`, `lint`, `build`, `install`, `docs`
  and `clean` targets.
- [`prek`](https://prek.j178.dev/) to the `dev` dependency group, with a pre-commit hook that runs `ruff check`.
  `make setup` installs the hook.
- GitHub issue forms for bug reports and feature requests, and a pull request template.
- A Dependabot configuration that proposes updates for the `uv` dependencies and the GitHub Actions every two
  months.
- CodeQL analysis of the GitHub Actions workflows, next to the Python sources.

### Changed

- `convert` now gives the JA-EN note type a fixed ID and derives the deck ID from the deck name. Converting
  the same CSV file again therefore updates the deck already in Anki, where each run previously created a new
  note type and a new deck. Decks converted with earlier versions keep their random IDs, so the first import
  after this update adds one more JA-EN note type and a separate deck.
- File logging is now opt-in. Previously `error.log` was always written; it is now only produced when
  `MIDORIANKI_ENABLE_FILELOGGER=1`.
- The log file is renamed from `error.log` to `midorianki.log`, since it records messages of every level, not
  only errors. An `error.log` left behind by earlier versions is not removed.
- Moved the usage, configuration and development instructions from the readme into the documentation site.
- Bumped the GitHub Actions workflows: `actions/checkout` from v5 to v7, `astral-sh/setup-uv` from v5 to
  v10.4.2, and `softprops/action-gh-release` from v2 to v3. `setup-uv` is pinned to an exact version, since it
  no longer publishes major version tags.
- Release candidate tags such as `v4.1.0-rc.1` now create a GitHub prerelease instead of a regular release.
- The workflows declare the token permissions they need, and no longer keep the Git token after checkout.

## Version 4.0.0 (28 Aug 2026)

This release marks a new milestone for this project. The build tools as well as the underlying
implementation have been brought up to speed with modern development best practices. Alongside
this change, a new `import` command has been implemented that bridges the gap between creating
new decks and importing them into Anki autonomously. Note that for these and other reasons (such
as the renaming of the `--file` argument to `--path`), this release contains breaking changes.
However, the `convert` command still produces exactly the same output as before.

### Added

- An `import` command that pushes an existing APKG deck into a running Anki via the
  [AnkiConnect](https://ankiweb.net/shared/info/2055492159) add-on (code `2055492159`), from where
  Anki's own sync carries it to AnkiWeb.
- Support for Python 3.12, 3.13, and 3.14.
- A `logger` module exposing `init_logger(enable_console_logger)`, which configures the package-root
  logger: the file log (`error.log`) is always written, INFO and WARNING records reach the console
  only when enabled, and errors are always reported to stderr.
- Short, color-highlighted log level names on the console (`DBG`, `INF`, `WRN`, `ERR`, `FTL`),
  rendered as `[ INF ]`.
- [`ruff`](https://docs.astral.sh/ruff/) to the `dev` dependency group for linting and formatting,
  configured in `pyproject.toml` to enforce Google-style docstrings.
- Shell completion for bash, zsh, fish, and PowerShell, provided by `typer`. Install it into the
  current shell with `midorianki --install-completion`, or print the completion script to stdout with
  `midorianki --show-completion` to place it manually.

### Changed

- Renamed the `--file` option to `--path` on both the `convert` and `import` commands.
- Migrated the command-line interface from `argparse` to
  [`typer`](https://typer.tiangolo.com/). `--verbose` and `--no-verbose` are now global options that
  apply to every subcommand and must precede it.
- Migrated the build system from `setup.py` (setuptools) to a `pyproject.toml`-based build using the
  `hatchling` backend, managed with [`uv`](https://docs.astral.sh/uv/).
- Consolidated the runtime and development dependencies from `requirements/*.txt` into
  `pyproject.toml`.
- Replaced the `colorama` and `tqdm` dependencies with [`rich`](https://github.com/Textualize/rich)
  for progress bars and terminal output.
- Routed all status and error output through the `rich`-backed logger instead of ad-hoc print helpers.
- Bumped the GitHub Actions workflows to Node 24 runtimes: `actions/checkout` from v4 to v5, and the
  CodeQL action from v3 to v4.

### Removed

- `setup.py`, `MANIFEST.in`, and the `requirements/*.txt` files, superseded by `pyproject.toml`.
- The `print_on_success`, `print_on_info`, `print_on_warning`, and `print_on_error` helpers, along
  with the module-level `logger`, `shutdown`, and `clear` utilities in `utils`, superseded by the new
  `logger` module.

## Version 3.0.1 (26 Aug 2024)

### Security

- Bump `tqdm` from 4.66.1 to 4.66.3.
- Bump `setuptools` from 68.2.2 to 70.0.0.

## Version 3.0.0 (8 Nov 2023)

Refactors the entire code base to follow current best practices.

## Version 2.0.1 (21 Oct 2021)

### Changed

- Reduced verbose command output.

### Fixed

- Corrected spelling mistakes and minor code style issues.

## Version 2.0.0 (20 Oct 2021)

Rewrites the entire application from scratch by employing a well-tested design pattern, courtesy of
the Advanced Systems organization.
