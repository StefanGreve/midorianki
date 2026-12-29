#!/usr/bin/env python3

"""Logging configuration for the midorianki package."""

import logging
import os
from logging import Logger

from rich.console import Console
from rich.logging import RichHandler
from rich.text import Text

from .metadata import __package__
from .utils import get_resource_path

logging.addLevelName(logging.DEBUG, "DBG")
logging.addLevelName(logging.INFO, "INF")
logging.addLevelName(logging.WARNING, "WRN")
logging.addLevelName(logging.ERROR, "ERR")
logging.addLevelName(logging.CRITICAL, "FTL")

_LEVEL_STYLES = {
    logging.DEBUG: "logging.level.debug",
    logging.INFO: "logging.level.info",
    logging.WARNING: "logging.level.warning",
    logging.ERROR: "logging.level.error",
    logging.CRITICAL: "logging.level.critical",
}

_BRACKET_STYLE = "grey50"


class BracketRichHandler(RichHandler):
    """
    Render the level name in muted brackets with the name color-highlighted.

    Produces console output such as ``[ INF ]``.
    """

    def get_level_text(self, record: logging.LogRecord) -> Text:
        """
        Return the bracketed, color-highlighted level text for a record.

        Args:
            record: Log record whose level name is rendered.

        Returns:
            The ``[ LEVEL ]`` text with the level name styled by severity.
        """
        style = _LEVEL_STYLES.get(record.levelno, "logging.level.info")
        return Text.assemble(("[ ", _BRACKET_STYLE), (record.levelname, style), (" ]", _BRACKET_STYLE))


def init_logger(enable_console_logger: bool) -> Logger:
    """
    Configure and return the package-root logger.

    An error handler that reports errors to stderr is always attached. A file
    handler that writes detailed records to ``midorianki.log`` is attached only
    when the ``MIDORIANKI_ENABLE_FILELOGGER`` environment variable is set to
    ``"1"``.
    Handlers are attached to the package-root logger so that records from any
    submodule (``getLogger(__name__)``) propagate up to them.

    Args:
        enable_console_logger: When ``True``, also emit INFO and WARNING records
            to stdout via rich. Errors are always reported to stderr regardless
            of this flag; file logging is governed by
            ``MIDORIANKI_ENABLE_FILELOGGER`` instead.

    Returns:
        The configured package-root logger.
    """
    logger = logging.getLogger(__package__)
    logger.setLevel(logging.DEBUG)

    if logger.handlers:
        return logger

    if os.environ.get("MIDORIANKI_ENABLE_FILELOGGER") == "1":
        log_file_path = get_resource_path(__package__) / "midorianki.log"
        _file_handler = logging.FileHandler(log_file_path)
        _file_handler.setFormatter(
            logging.Formatter(
                "%(asctime)s::%(levelname)s::%(lineno)d::%(name)s::%(message)s", datefmt="%Y-%m-%d %H:%M:%S"
            )
        )
        logger.addHandler(_file_handler)

    error_console = Console(stderr=True)
    _error_handler = BracketRichHandler(console=error_console, level=logging.ERROR, show_time=False, show_path=False)
    _error_handler.setFormatter(logging.Formatter("%(message)s"))
    logger.addHandler(_error_handler)

    if enable_console_logger:
        console = Console()
        _console_handler = BracketRichHandler(console=console, level=logging.INFO, show_time=False, show_path=False)
        _console_handler.setFormatter(logging.Formatter("%(message)s"))
        _console_handler.addFilter(lambda record: record.levelno < logging.ERROR)
        logger.addHandler(_console_handler)

    return logger
