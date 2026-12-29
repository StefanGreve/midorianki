---
title: Usage
date: 2026-12-28
description: Convert a CSV file into an Anki deck, import the deck through AnkiConnect, and install shell completion.
navigationOrder: 1
enableSyntaxHighlighting: true
---

# Usage

[TOC]

## Get help

```bash
midorianki --help
```

## Convert a CSV file

```bash
midorianki convert --path <csv> [--name <string>] [--dest <path>]
```

The deck name defaults to the file stem of the CSV file if `--name` is not specified. The default target directory
is the current working directory.

Pass `--no-verbose` before the command to silence status output. Errors are still reported. It is a global flag,
so it must precede the subcommand:

```bash
midorianki --no-verbose convert --path <csv>
```

## Import a deck into Anki

The `import` command pushes an existing `.apkg` deck straight into your local Anki collection via
[AnkiConnect](https://ankiweb.net/shared/info/2055492159), from where Anki's own sync carries it to AnkiWeb.

```bash
midorianki import --path ./deck_title.apkg
```

The deck lands under the name baked into the `.apkg`. Use `convert --name` to set that name beforehand. Pass
`--host` and `--port` if AnkiConnect does not listen on the default `127.0.0.1:8765`.

> [!IMPORTANT]
> In order to use the `import` command, you need the `AnkiConnect` add-on. To install it, navigate to
> `Tools > Add-ons`, click `Get Add-ons...` and enter the code `2055492159`. Afterwards, restart Anki.
> Anki must be running whenever you import a deck.

## Shell completion

Install shell completion for your shell (bash, zsh, fish, or PowerShell) with:

```bash
midorianki --install-completion
```

Or print the completion script to stdout and place it yourself by using the `--show-completion` flag.

## Example

```bash
# download a test file
curl https://gist.githubusercontent.com/StefanGreve/5d8d3111eb4e29bbce691f6ef2ebb656/raw/4a8b081086fa4174b64c6f86be33fb07fa36590f/kaze-no-uta-wo-kike.csv --output test.csv

# creates a deck_title.apkg file in the home directory
midorianki convert --path ./test.csv --name "deck_title" --dest $HOME
# import the deck into Anki
midorianki import --path $HOME/deck_title.apkg
```
