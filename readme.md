<div align="center">

# MidoriAnki

[![Build][build-badge]][build-workflow]
[![CodeQL][codeql-badge]][codeql-workflow]
[![Release][release-badge]][release-workflow]
[![Version][version-badge]][releases]
[![Python][python-badge]][python-download]
![Platform][platform-badge]
[![License][license-badge]][license]
</div>

This project is a CLI that converts CSV files from
[Midori](https://apps.apple.com/us/app/midori-japanese-dictionary/id385231773)
into [Anki](https://apps.ankiweb.net/) APKG decks. You can also use your own CSV
files as long as they follow the `kanji,kana,meaning` convention mandated by the
`midorianki` application.

## Screenshot

![Screenshot](https://raw.githubusercontent.com/StefanGreve/midorianki/abb402bd031616eb0051dc7f1199d18aa6f2e89b/samples/screenshot.png)

## Installation

Follow the installation steps below to set up this terminal application. See also
`pyproject.toml` to examine the dependency graph.

[`uv`](https://docs.astral.sh/uv/) is the recommended way to install this
Python application in an isolated environment:

```bash
uv tool install git+https://github.com/StefanGreve/midorianki.git
```

Once installed, run it directly with `midorianki <args>`.

## Basic Usage

Get help:

```bash
midorianki --help
```

Create a new Anki deck:

```bash
midorianki convert --path <csv> [--name <string>] [--dest <path>]
```

The deck name defaults to `csv`'s file stem if `--name` is not specified.
The default target directory is always the current working directory.

Pass `--no-verbose` before the command to silence status output (errors are still
reported); it is a global flag, so it must precede the subcommand:

```bash
midorianki --no-verbose convert --path <csv>
```

Install shell completion for your shell (bash, zsh, fish, or PowerShell) with:

```bash
midorianki --install-completion
```

Or print the completion script to stdout and place it yourself by using the
`--show-completion` flag.

The `import` command pushes an existing `.apkg` deck straight into your local
Anki collection via [AnkiConnect](https://ankiweb.net/shared/info/2055492159),
from where Anki's own sync carries it to AnkiWeb.

```bash
midorianki import --path ./deck_title.apkg
```

The deck lands under the name baked into the `.apkg`; use `convert --name` to set
that name beforehand. Pass `--host`/`--port` if AnkiConnect does not listen on the
default `127.0.0.1:8765`.

> [!IMPORTANT]
> In order to use the `import` command, you need the `AnkiConnect` add-on. To install it, navigate to
> `Tools > Add-ons`, click `Get Add-ons...` and enter the code `2055492159`. Afterwards, restart Anki.
> Anki must be running whenever you import a deck.

### Example

```bash
# download a test file
curl https://gist.githubusercontent.com/StefanGreve/5d8d3111eb4e29bbce691f6ef2ebb656/raw/4a8b081086fa4174b64c6f86be33fb07fa36590f/kaze-no-uta-wo-kike.csv --output test.csv

# creates a deck_title.apkg file in the home directory
midorianki convert --path ./test.csv --name "deck_title" --dest $HOME
# import the deck into Anki
midorianki import --path $HOME/deck_title.apkg
```

## Environment Variables

The following environment variables adjust the application's behavior:

| Variable | Value | Effect |
| --- | --- | --- |
| `MIDORIANKI_ENABLE_FILELOGGER` | `1` | Enables the file logger, which writes detailed records to `error.log`. When unset (or any other value), no log file is written. Console and stderr output are unaffected. |

The `error.log` file is written to a platform-specific application directory:

| Platform | Location |
| --- | --- |
| Windows | `%LOCALAPPDATA%\midorianki\error.log` |
| macOS | `~/Library/Application Support/midorianki/error.log` |
| Other | `~/.config/midorianki/error.log` |

Enable it before invoking the application:

```bash
export MIDORIANKI_ENABLE_FILELOGGER=1
midorianki convert --path ./test.csv
```

```pwsh
$env:MIDORIANKI_ENABLE_FILELOGGER = "1"
midorianki convert --path ./test.csv
```

## Developer Notes

Set up a development environment with `uv` and GNU Make. `make setup` creates a
managed virtual environment with the runtime and dev dependencies, installs the
pre-commit hook and enables commit and tag signing for this clone:

```bash
git clone https://github.com/StefanGreve/midorianki.git
cd midorianki/
make setup
```

Run the application from this environment with `uv run midorianki <args>`.

Alternatively, open the repository in the dev container defined in `.devcontainer/`,
which runs `make setup` on creation. Its virtual environment lives on a
named volume, so it never collides with a `.venv` created on the host. Inside the
container, `127.0.0.1` refers to the container itself; to reach AnkiConnect on the
host, pass `--host host.docker.internal` and set AnkiConnect's `webBindAddress` to
`0.0.0.0`.

Public functions are documented with
[Google-style docstrings](https://github.com/google/styleguide/blob/gh-pages/pyguide.md#38-comments-and-docstrings). [`ruff`](https://docs.astral.sh/ruff/) enforces linting (including the docstring convention) and formatting; its configuration lives in `pyproject.toml`. A
[`prek`](https://prek.j178.dev/) pre-commit hook runs `ruff check` on the staged
Python files. The other development tasks are Make targets:

```bash
make lint       # ruff check, and ruff format --check
make build      # sdist and wheel in dist/
make install    # the local source as a global uv tool
make clean      # removes dist/ and the global uv tool
```

Apply the formatting with `uv run ruff format`.

[build-badge]: https://github.com/StefanGreve/midorianki/actions/workflows/python-app.yml/badge.svg
[build-workflow]: https://github.com/StefanGreve/midorianki/actions/workflows/python-app.yml
[codeql-badge]: https://github.com/StefanGreve/midorianki/actions/workflows/codeql-analysis.yml/badge.svg
[codeql-workflow]: https://github.com/StefanGreve/midorianki/actions/workflows/codeql-analysis.yml
[release-badge]: https://github.com/StefanGreve/midorianki/actions/workflows/python-release.yml/badge.svg?event=push
[release-workflow]: https://github.com/StefanGreve/midorianki/actions/workflows/python-release.yml
[version-badge]: https://img.shields.io/github/v/release/StefanGreve/midorianki
[releases]: https://github.com/StefanGreve/midorianki/releases
[python-badge]: https://img.shields.io/badge/Python-3.11%20%7C%203.12%20%7C%203.13%20%7C%203.14-3776AB
[python-download]: https://www.python.org/downloads/
[platform-badge]: https://img.shields.io/badge/platform-macOS%20%7C%20Linux%20%7C%20Windows-lightgrey
[license-badge]: https://img.shields.io/github/license/StefanGreve/midorianki?color=green
[license]: LICENSE
