"""
Command line interface.
"""

from __future__ import annotations

from pathlib import Path
from .config import DEFAULT_SOURCE

import argparse

from .console import (
    info,
    rule,
    success,
    warning,
)

from .converter import (
    ReplayIndexer,
    RunOptions,
)

from .ffmpeg import (
    FFmpegError,
    check_dependencies,
)

from .scanner import (
    scan_recordings,
)

from .utils import (
    format_elapsed,
)


def build_parser() -> argparse.ArgumentParser:

    parser = argparse.ArgumentParser(
        prog="ReplayIndexer",
        description=(
            "Convert GNOME screen recordings into "
            "indexed trading replays."
        ),
    )

    parser.add_argument(
        "--source",
        type=str,
        help="Source directory containing recordings.",
    )

    parser.add_argument(
        "--last",
        action="store_true",
        help="Convert only the newest recording.",
    )

    parser.add_argument(
        "--all",
        action="store_true",
        help="Process every recording in the source folder.",
    )

    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Show what would be processed.",
    )

    return parser


def run(args: argparse.Namespace) -> int:

    try:

        check_dependencies()

    except FFmpegError as exc:

        warning(str(exc))

        return 1

    source = (
        Path(args.source).expanduser().resolve()
        if args.source
        else DEFAULT_SOURCE
    )

    info(f"Source: {source}")

    recordings = scan_recordings(
        source,
        last_only=args.last,
        all_recordings=args.all,
    )

    if not recordings:

        warning("No recordings found.")

        return 0

    rule("ReplayIndexer")

    info(
        f"Found {len(recordings)} recording(s)"
    )

    options = RunOptions(
        source=source,
        recordings=recordings,
        dry_run=args.dry_run,
    )

    replay = ReplayIndexer(
        options,
    )

    summary = replay.run()

    rule("Summary")

    success(
        f"Converted : {summary.converted}"
    )

    success(
        f"Archived  : {summary.archived}"
    )

    info(
        f"Skipped   : {summary.skipped}"
    )

    warning(
        f"Failed    : {summary.failed}"
    )

    info(
        f"Elapsed   : "
        f"{format_elapsed(summary.elapsed)}"
    )

    return 0


def main() -> int:

    parser = build_parser()

    args = parser.parse_args()

    if args.last and args.all:
        parser.error(
            "--last and --all cannot be used together."
        )

    return run(args)