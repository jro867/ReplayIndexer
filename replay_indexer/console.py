"""
Shared Rich console utilities.
"""

from __future__ import annotations

from rich.console import Console

from .config import (
    ERROR_STYLE,
    INFO_STYLE,
    RULE_STYLE,
    SUCCESS_STYLE,
    WARNING_STYLE,
)

console = Console()


def rule(title: str) -> None:
    """
    Print a section divider.
    """
    console.rule(
        title,
        style=RULE_STYLE,
    )


def info(message: str) -> None:
    """
    Print an informational message.
    """
    console.print(
        message,
        style=INFO_STYLE,
    )


def success(message: str) -> None:
    """
    Print a success message.
    """
    console.print(
        message,
        style=SUCCESS_STYLE,
    )


def warning(message: str) -> None:
    """
    Print a warning.
    """
    console.print(
        message,
        style=WARNING_STYLE,
    )


def error(message: str) -> None:
    """
    Print an error.
    """
    console.print(
        message,
        style=ERROR_STYLE,
    )