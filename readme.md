<div align="center">

# MidoriAnki

[![Build][build-badge]][build-workflow]
[![CodeQL][codeql-badge]][codeql-workflow]
[![Documentation][docs-badge]][docs-site]
[![Release][release-badge]][release-workflow]
[![PyPI Publish][pypi-publish-badge]][pypi-publish-workflow]
[![PyPI][pypi-badge]][pypi-project]
[![Python][python-badge]][python-download]
![Platform][platform-badge]
[![License][license-badge]][license]
</div>

This project is a CLI that converts CSV files from
[Midori](https://apps.apple.com/us/app/midori-japanese-dictionary/id385231773)
into [Anki](https://apps.ankiweb.net/) APKG decks. You can also use your own CSV
files as long as they follow the `kanji,kana,meaning` convention mandated by the
`midorianki` application.

![Screenshot](https://raw.githubusercontent.com/StefanGreve/midorianki/abb402bd031616eb0051dc7f1199d18aa6f2e89b/samples/screenshot.png)

## Installation

[`uv`](https://docs.astral.sh/uv/) is the recommended way to install this
Python application in an isolated environment:

```bash
uv tool install git+https://github.com/StefanGreve/midorianki.git
```

For the usage, the configuration and the development setup, see the
[documentation][docs-site].

[build-badge]: https://github.com/StefanGreve/midorianki/actions/workflows/python-app.yml/badge.svg
[build-workflow]: https://github.com/StefanGreve/midorianki/actions/workflows/python-app.yml
[codeql-badge]: https://github.com/StefanGreve/midorianki/actions/workflows/codeql-analysis.yml/badge.svg
[codeql-workflow]: https://github.com/StefanGreve/midorianki/actions/workflows/codeql-analysis.yml
[docs-badge]: https://github.com/StefanGreve/midorianki/actions/workflows/docs.yml/badge.svg
[docs-site]: https://stefangreve.github.io/midorianki/
[release-badge]: https://github.com/StefanGreve/midorianki/actions/workflows/python-release.yml/badge.svg?event=push
[release-workflow]: https://github.com/StefanGreve/midorianki/actions/workflows/python-release.yml
[pypi-publish-badge]: https://github.com/StefanGreve/midorianki/actions/workflows/pypi-publish.yml/badge.svg?event=push
[pypi-publish-workflow]: https://github.com/StefanGreve/midorianki/actions/workflows/pypi-publish.yml
[pypi-badge]: https://img.shields.io/pypi/v/midorianki
[pypi-project]: https://pypi.org/project/midorianki/
[python-badge]: https://img.shields.io/pypi/pyversions/midorianki
[python-download]: https://www.python.org/downloads/
[platform-badge]: https://img.shields.io/badge/platform-macOS%20%7C%20Linux%20%7C%20Windows-lightgrey
[license-badge]: https://img.shields.io/github/license/StefanGreve/midorianki?color=green
[license]: LICENSE
