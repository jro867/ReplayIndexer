# Video Converter

A command-line tool for batch-converting video files using FFmpeg.

## Features

- Scan directories for video files
- Convert between formats with configurable presets
- Structured logging

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
python convert.py --help
```

## Project layout

```
convert.py            # entry point
replay_indexer/
├── __init__.py
├── cli.py            # argument parsing / command dispatch
├── config.py         # configuration handling
├── converter.py      # high-level conversion orchestration
├── ffmpeg.py         # FFmpeg command building / invocation
├── logger.py         # logging setup
├── scanner.py        # filesystem scanning for input files
└── utils.py          # shared helpers
```

## Requirements

- Python 3.9+
- FFmpeg available on your `PATH`
