---
title: Configuration
date: 2026-12-28
description: The environment variables of MidoriAnki and the location of its log file.
---

# Configuration

[TOC]

## Environment variables

The following environment variables adjust the application's behavior:

| Variable                       | Value | Effect                                                                                                                                                                    |
| ------------------------------ | ----- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `MIDORIANKI_ENABLE_FILELOGGER` | `1`   | Enables the file logger, which writes detailed records to `error.log`. When unset (or any other value), no log file is written. Console and stderr output are unaffected. |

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

The `error.log` file is written to a platform-specific application directory:

| Platform | Location                                             |
| -------- | ---------------------------------------------------- |
| Windows  | `%LOCALAPPDATA%\midorianki\error.log`                |
| macOS    | `~/Library/Application Support/midorianki/error.log` |
| Other    | `~/.config/midorianki/error.log`                     |
