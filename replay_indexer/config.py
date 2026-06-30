"""
Application configuration.

All project-wide constants live here.
"""

from __future__ import annotations

import os
from pathlib import Path

# -----------------------------------------------------------------------------
# Directories
# -----------------------------------------------------------------------------

DEFAULT_SOURCE = Path.home() / "Videos" / "Screencasts"

CONVERTED_DIR_NAME = "converted"

ARCHIVE_DIR_NAME = "archive"

# -----------------------------------------------------------------------------
# FFmpeg
# -----------------------------------------------------------------------------

VIDEO_CODEC = "libvpx"

VIDEO_BITRATE = "4M"

KEYFRAME_INTERVAL = 60

AUTO_ALT_REF = "0"

DEADLINE = "good"

CPU_USED = "2"

ROW_MT = "1"

DEFAULT_THREADS = os.cpu_count() or 4

# -----------------------------------------------------------------------------
# File Naming
# -----------------------------------------------------------------------------

TEMP_FILE_PREFIX = "tmp"

UNKNOWN_TICKER = "UNKNOWN"

OUTPUT_EXTENSION = ".webm"

TIMESTAMP_FORMAT = "%Y_%m_%d_%H_%M_%S"

YEAR_FORMAT = "%Y"

MONTH_FORMAT = "%m"

DATE_FORMAT = "%Y_%m_%d"

TIME_FORMAT = "%H:%M:%S"

# -----------------------------------------------------------------------------
# Supported Input Files
# -----------------------------------------------------------------------------

SUPPORTED_EXTENSIONS = {
    ".webm",
}

# -----------------------------------------------------------------------------
# Rich
# -----------------------------------------------------------------------------

RULE_STYLE = "bold cyan"

SUCCESS_STYLE = "green"

ERROR_STYLE = "red"

WARNING_STYLE = "yellow"

INFO_STYLE = "cyan"

# -----------------------------------------------------------------------------
# Misc
# -----------------------------------------------------------------------------

VERIFY_OUTPUT = True