# My Claude Code Skills

This repository contains a collection of custom skills for [Claude Code](https://github.com/anthropics/claude-code).

## Available Skills

### 1. [NotebookLM Skill](./notebooklm-skill)

A powerful skill that allows Claude Code to chat directly with [Google NotebookLM](https://notebooklm.google/).

- **Features**: Source-grounded answers, library management, persistent authentication.
- **Use case**: Asking questions about your documents/knowledge base directly within Claude.

### 2. [yt-dlp Skill](./yt-dlp-skill)

A utility skill to download videos using `yt-dlp`.

- **Features**: Download videos from YouTube and other platforms.
- **Use case**: Quickly download video resources referenced in your workflow.

## Installation

To use these skills with Claude Code on your local machine:

1.  Clone this repository to your skills directory (usually `~/.claude/skills`):

    ```bash
    mkdir -p ~/.claude/skills
    git clone https://github.com/YourUsername/Skills.git ~/.claude/skills/my-skills
    ```

2.  Ask Claude:
    ```
    "What skills do I have?"
    ```

## Structure

Each skill is a self-contained directory containing:

- `SKILL.md`: The main instruction file for Claude.
- `scripts/`: Python scripts that implement the skill's functionality.
- `requirements.txt`: Python dependencies.
- `.venv/`: A virtual environment auto-created by the skill (not committed to git).

## Contributing

Feel free to add more skills to this repository!
