"""
Wrapper around ffmpeg and ffprobe.
"""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

from .config import (
    AUTO_ALT_REF,
    CPU_USED,
    DEADLINE,
    DEFAULT_THREADS,
    KEYFRAME_INTERVAL,
    ROW_MT,
    VERIFY_OUTPUT,
    VIDEO_BITRATE,
    VIDEO_CODEC,
)


class FFmpegError(RuntimeError):
    """Raised when ffmpeg or ffprobe fails."""


def check_dependencies() -> None:
    """
    Ensures ffmpeg and ffprobe are installed.
    """

    missing: list[str] = []

    if shutil.which("ffmpeg") is None:
        missing.append("ffmpeg")

    if shutil.which("ffprobe") is None:
        missing.append("ffprobe")

    if missing:
        raise FFmpegError(
            "Missing required executables: "
            + ", ".join(missing)
        )


def convert(
    source: Path,
    destination: Path,
) -> None:
    """
    Converts a recording into a seekable WebM.
    """

    command = [
        "ffmpeg",
        "-y",

        "-i",
        str(source),

        "-c:v",
        VIDEO_CODEC,

        "-b:v",
        VIDEO_BITRATE,

        "-g",
        str(KEYFRAME_INTERVAL),

        "-keyint_min",
        str(KEYFRAME_INTERVAL),

        "-auto-alt-ref",
        AUTO_ALT_REF,

        "-deadline",
        DEADLINE,

        "-cpu-used",
        CPU_USED,

        "-threads",
        str(DEFAULT_THREADS),

        "-row-mt",
        ROW_MT,

        str(destination),
    ]

    try:

        subprocess.run(
            command,
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.PIPE,
            text=True,
        )

    except subprocess.CalledProcessError as exc:

        raise FFmpegError(
            exc.stderr.strip()
        ) from exc


def verify(
    video: Path,
) -> bool:
    """
    Returns True if ffprobe successfully reads
    the generated recording.
    """

    if not VERIFY_OUTPUT:
        return True

    command = [
        "ffprobe",

        "-v",
        "error",

        "-show_entries",
        "format=duration",

        "-of",
        "default=noprint_wrappers=1:nokey=1",

        str(video),
    ]

    result = subprocess.run(
        command,
        capture_output=True,
        text=True,
    )

    return result.returncode == 0