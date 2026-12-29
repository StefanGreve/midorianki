---
title: MidoriAnki
date: 2026-12-28
description: A CLI that converts CSV files from Midori into Anki decks and imports them through AnkiConnect.
enableSyntaxHighlighting: true
---

# MidoriAnki

MidoriAnki is a CLI that converts CSV files from
[Midori](https://apps.apple.com/us/app/midori-japanese-dictionary/id385231773) into [Anki](https://apps.ankiweb.net/)
APKG decks. You can also use your own CSV files as long as they follow the `kanji,kana,meaning` convention that
`midorianki` expects.

![Screenshot](https://raw.githubusercontent.com/StefanGreve/midorianki/abb402bd031616eb0051dc7f1199d18aa6f2e89b/samples/screenshot.png)

## Install

[`uv`](https://docs.astral.sh/uv/) installs the application in an isolated environment:

```bash
uv tool install midorianki
```

For the unreleased state of the `master` branch, install from Git instead:

```bash
uv tool install git+https://github.com/StefanGreve/midorianki.git
```

Once installed, run it directly with `midorianki <args>`. See `pyproject.toml` for the dependencies.

## Where to go next

- [Usage](usage.md): converting a CSV file, importing a deck into Anki, and shell completion.
- [Configuration](configuration.md): the environment variables and the location of the log file.
- [Development](development.md): the development environment, the dev container and the Make targets.
