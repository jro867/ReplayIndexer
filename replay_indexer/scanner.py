"""
Locate recordings that should be processed.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

from .config import SUPPORTED_EXTENSIONS


@dataclass(slots=True, frozen=True)
class Recording:
    """
    Represents a source recording.
    """

    path: Path
    created_at: datetime

    @property
    def name(self) -> str:
        return self.path.name

    @property
    def timestamp(self) -> str:
        return self.created_at.strftime("%H:%M:%S")


def scan_recordings(
    source: Path,
    *,
    last_only: bool = False,
    all_recordings: bool = False,
) -> list[Recording]:
    """
    Scan a directory for recordings.

    If last_only=True:
        Returns only the newest recording.

    Otherwise:
        Returns every recording created today.
    """

    recordings: list[Recording] = []

    today = datetime.now().date()

    for file in source.iterdir():

        if not file.is_file():
            continue

        if file.suffix.lower() not in SUPPORTED_EXTENSIONS:
            continue

        created = datetime.fromtimestamp(
            file.stat().st_mtime
        )

        if (
            not all_recordings
            and not last_only
            and created.date() != today
        ):
            continue

        recordings.append(
            Recording(
                path=file,
                created_at=created,
            )
        )

    recordings.sort(
        key=lambda recording: recording.created_at
    )

    if last_only and recordings:
        return [recordings[-1]]

    return recordings