---
name: yt-dlp
description: Download videos from YouTube and other sites using yt-dlp. Supports various video platforms. Handles installation and environment automatically.
---

# yt-dlp Video Downloader Skill

Use this skill to download videos from given URLs. The skill manages its own python environment and `yt-dlp` installation.

## Usage

**Always use the `run.py` wrapper to execute commands.** This ensures dependencies are met.

### Download a Video

To download a video, provide the URL:

```bash
python scripts/run.py download_video.py --url "https://www.youtube.com/watch?v=..."
```

By default, videos are saved to `~/Downloads` (if available) or `downloads/` inside the skill directory.

### Specify Output Directory

You can optionally specify a destination folder:

```bash
python scripts/run.py download_video.py --url "..." --output-dir "/path/to/save"
```

## Troubleshooting

- If `ssl` or `certificate` errors occur, it might be a python environment issue on the host machine, but the venv usually handles it.
- If a video fails, check if the URL is valid and accessible.
