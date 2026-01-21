# yt-dlp Claude Code Skill

**Download videos from YouTube and other platforms directly within [Claude Code](https://github.com/anthropics/claude-code).**

> Uses [yt-dlp](https://github.com/yt-dlp/yt-dlp) to handle video downloading reliably.

## Features

- Download videos by URL.
- Smart output directory management (defaults to `~/Downloads` or `./downloads`).
- Auto-upgrade capability for `yt-dlp`.

## Usage

### Download a video

Simply ask Claude:

> "Download this video: https://www.youtube.com/watch?v=..."

Or:

> "Use yt-dlp to download [URL]"

### Upgrade yt-dlp

If downloads are failing due to outdated extractors:

> "Upgrade the yt-dlp skill"

## Installation

This skill is part of your local skills collection. No special installation is needed if the parent directory is registered with Claude Code.

On first run, it will automatically:

1.  Create a `.venv` virtual environment.
2.  Install `yt-dlp`.

## Directory Structure

```
yt-dlp-skill/
├── SKILL.md              # Instructions for Claude
├── scripts/              # Python scripts
│   ├── download_video.py # Main download logic
│   ├── run.py            # Entry point & venv management
│   └── upgrade.py        # Updates yt-dlp package
├── requirements.txt      # Dependencies
└── .venv/                # Auto-created virtual environment
```
