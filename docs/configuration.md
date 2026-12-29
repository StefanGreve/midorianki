---
title: Configuration
date: 2026-12-28
description: The environment variables of MidoriAnki and the location of its log file.
navigationOrder: 2
enableSyntaxHighlighting: true
---

# Configuration

[TOC]

## Environment variables

The following environment variables adjust the application's behavior:

| Variable                       | Value | Effect                                                                                                                                                                    |
| ------------------------------ | ----- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `MIDORIANKI_ENABLE_FILELOGGER` | `1`   | Enables the file logger, which writes detailed records to `midorianki.log`. When unset (or any other value), no log file is written. Console and stderr output are unaffected. |

Enable it before invoking the application:

```bash
export MIDORIANKI_ENABLE_FILELOGGER=1
midorianki convert --path ./test.csv
```

```pwsh
$env:MIDORIANKI_ENABLE_FILELOGGER = "1"
midorianki convert --path ./test.csv
```

## Log file

The `midorianki.log` file is written to a platform-specific application directory:

| Platform | Location                                                  |
| -------- | --------------------------------------------------------- |
| Windows  | `%LOCALAPPDATA%\midorianki\midorianki.log`                |
| macOS    | `~/Library/Application Support/midorianki/midorianki.log` |
| Other    | `~/.config/midorianki/midorianki.log`                     |
