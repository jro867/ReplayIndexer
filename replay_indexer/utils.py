"""
Shared utility functions.
"""

from __future__ import annotations

import shutil
from datetime import datetime
from pathlib import Path

from .config import (
    DATE_FORMAT,
    MONTH_FORMAT,
    OUTPUT_EXTENSION,
    TEMP_FILE_PREFIX,
    TIMESTAMP_FORMAT,
    YEAR_FORMAT,
)


def ensure_directory(path: Path) -> Path:
    """
    Creates a directory (including parents) if it doesn't already exist.
    Returns the Path for easy chaining.
    """
    path.mkdir(parents=True, exist_ok=True)
    return path


def build_output_directory(
    root: Path,
    folder_name: str,
    recording_time: datetime,
) -> Path:
    """
    Returns:

        root/
            folder_name/
                YYYY/
                    MM/
    """

    directory = (
        root
        / folder_name
        / recording_time.strftime(YEAR_FORMAT)
        / recording_time.strftime(MONTH_FORMAT)
    )

    ensure_directory(directory)

    return directory


def temporary_filename(
    directory: Path,
    recording_time: datetime,
) -> Path:
    """
    Returns a temporary filename used while encoding.

    Example:

        tmp_2026_06_25_07_35_47.webm
    """

    filename = (
        f"{TEMP_FILE_PREFIX}_"
        f"{recording_time.strftime(TIMESTAMP_FORMAT)}"
        f"{OUTPUT_EXTENSION}"
    )

    return directory / filename


def next_available_filename(
    directory: Path,
    ticker: str,
    recording_time: datetime,
) -> Path:
    """
    Returns the next available filename.

    Examples:

        AZI_2026_06_25_07_35_47.webm

        AZI_2026_06_25_07_35_47_2.webm
    """

    base = (
        f"{ticker.upper()}_"
        f"{recording_time.strftime(TIMESTAMP_FORMAT)}"
    )

    candidate = directory / f"{base}{OUTPUT_EXTENSION}"

    if not candidate.exists():
        return candidate

    counter = 2

    while True:

        candidate = directory / (
            f"{base}_{counter}"
            f"{OUTPUT_EXTENSION}"
        )

        if not candidate.exists():
            return candidate

        counter += 1


def archive_original(
    source: Path,
    archive_root: Path,
    recording_time: datetime,
) -> Path:
    """
    Moves the original recording into:

        archive/YYYY/MM/
    """

    destination_directory = build_output_directory(
        archive_root,
        "",
        recording_time,
    )

    destination = destination_directory / source.name

    shutil.move(source, destination)

    return destination


def preserve_timestamps(
    source: Path,
    destination: Path,
) -> None:
    """
    Copies timestamps and file metadata from the
    original recording to the converted recording.
    """

    shutil.copystat(
        source,
        destination,
    )


def recording_date(
    recording_time: datetime,
) -> str:
    """
    Returns:

        2026_06_25
    """

    return recording_time.strftime(
        DATE_FORMAT
    )


def recording_timestamp(
    recording_time: datetime,
) -> str:
    """
    Returns:

        2026_06_25_07_35_47
    """

    return recording_time.strftime(
        TIMESTAMP_FORMAT
    )


def format_elapsed(
    seconds: float,
) -> str:
    """
    Converts elapsed seconds into:

        HH:MM:SS
    """

    total = int(seconds)

    hours, remainder = divmod(
        total,
        3600,
    )

    minutes, seconds = divmod(
        remainder,
        60,
    )

    return (
        f"{hours:02}:"
        f"{minutes:02}:"
        f"{seconds:02}"
    )