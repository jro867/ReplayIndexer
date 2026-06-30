"""
Main conversion pipeline.
"""

from __future__ import annotations

import time

from dataclasses import dataclass
from pathlib import Path

from rich.prompt import Prompt

from .config import (
    ARCHIVE_DIR_NAME,
    CONVERTED_DIR_NAME,
    UNKNOWN_TICKER,
)

from .console import (
    error,
    info,
    rule,
    success,
)

from .ffmpeg import (
    FFmpegError,
    convert,
    verify,
)

from .scanner import Recording

from .utils import (
    archive_original,
    build_output_directory,
    format_elapsed,
    next_available_filename,
    preserve_timestamps,
    temporary_filename,
)


@dataclass(slots=True)
class PendingRecording:
    """
    Successfully encoded recording waiting
    for ticker assignment.
    """

    recording: Recording
    temporary_file: Path


@dataclass(slots=True)
class RunOptions:
    source: Path
    recordings: list[Recording]
    dry_run: bool = False


@dataclass(slots=True)
class RunSummary:
    converted: int = 0
    archived: int = 0
    skipped: int = 0
    failed: int = 0
    elapsed: float = 0.0


class ReplayIndexer:
    """
    Coordinates the replay indexing workflow.
    """

    def __init__(self, options: RunOptions):

        self.options = options

        self.summary = RunSummary()

        self.pending: list[PendingRecording] = []

    def run(self) -> RunSummary:

        start = time.perf_counter()

        if self.options.dry_run:

            self._dry_run()

        else:

            self._encode_recordings()

            self._index_recordings()

        self.summary.elapsed = (
            time.perf_counter() - start
        )

        return self.summary

    def _dry_run(self) -> None:

        rule("Dry Run")

        for recording in self.options.recordings:

            info(recording.path.as_posix())

        self.summary.skipped = len(
            self.options.recordings
        )

    def _encode_recordings(self) -> None:

        if not self.options.recordings:

            return

        rule("Encoding")

        total = len(self.options.recordings)

        for index, recording in enumerate(
            self.options.recordings,
            start=1,
        ):

            info(
                f"[{index}/{total}] "
                f"{recording.name}"
            )

            converted_directory = (
                build_output_directory(
                    self.options.source,
                    CONVERTED_DIR_NAME,
                    recording.created_at,
                )
            )

            temporary = temporary_filename(
                converted_directory,
                recording.created_at,
            )

            try:

                convert(
                    recording.path,
                    temporary,
                )

                verify(
                    temporary,
                )

                self.pending.append(
                    PendingRecording(
                        recording=recording,
                        temporary_file=temporary,
                    )
                )

                success("Encoded")

            except FFmpegError as exc:

                error(str(exc))

                self.summary.failed += 1


    
    def _index_recordings(self) -> None:

        if not self.pending:

            return

        rule("Index Recordings")

        total = len(self.pending)

        for index, pending in enumerate(
            self.pending,
            start=1,
        ):

            recording = pending.recording

            info(
                f"[{index}/{total}] "
                f"{recording.timestamp}"
            )

            ticker = self._prompt_ticker()

            converted_directory = (
                build_output_directory(
                    self.options.source,
                    CONVERTED_DIR_NAME,
                    recording.created_at,
                )
            )

            destination = (
                next_available_filename(
                    converted_directory,
                    ticker,
                    recording.created_at,
                )
            )

            pending.temporary_file.rename(
                destination
            )

            preserve_timestamps(
                recording.path,
                destination,
            )

            archive_original(
                recording.path,
                self.options.source
                / ARCHIVE_DIR_NAME,
                recording.created_at,
            )

            self.summary.converted += 1
            self.summary.archived += 1

            success(
                f"Saved: {destination.name}"
            )

    def _prompt_ticker(self) -> str:

        ticker = (
            Prompt.ask(
                "\nTicker"
            )
            .strip()
            .upper()
        )

        if ticker:

            return ticker

        return UNKNOWN_TICKER

    @property
    def results(self) -> RunSummary:
        """
        Convenience property.
        """

        return self.summary

    @property
    def pending_recordings(
        self,
    ) -> list[PendingRecording]:
        """
        Returns successfully encoded recordings.
        """

        return self.pending



    def has_work(self) -> bool:
        """
        Returns True if there are recordings to process.
        """

        return bool(self.options.recordings)

    def recording_count(self) -> int:
        """
        Returns the number of recordings supplied
        in the current run.
        """

        return len(self.options.recordings)

    def pending_count(self) -> int:
        """
        Returns the number of successfully encoded
        recordings waiting for ticker assignment.
        """

        return len(self.pending)

    def failed_count(self) -> int:
        """
        Returns the number of failed recordings.
        """

        return self.summary.failed

    def skipped_count(self) -> int:
        """
        Returns the number of skipped recordings.
        """

        return self.summary.skipped

    def converted_count(self) -> int:
        """
        Returns the number of successfully indexed
        recordings.
        """

        return self.summary.converted

    def archived_count(self) -> int:
        """
        Returns the number of archived originals.
        """

        return self.summary.archived

    def elapsed(self) -> str:
        """
        Returns the elapsed runtime formatted
        as HH:MM:SS.
        """

        return format_elapsed(
            self.summary.elapsed
        )