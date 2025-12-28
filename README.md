# Quick Prompt

An Alfred workflow for saving, searching, and instantly reusing one-line prompts for coding agents.

Quickly store useful prompts (e.g., instructions for AI coding tools), search them with fuzzy matching, and paste them into your current app with a single action. No context switching, no files to open — just type, select, and paste.

## Why I Built This

While coding agents work, new ideas pop up — but you can't act on them yet. Quick Prompt lets you capture those ideas instantly, so nothing gets lost.

## Features

- **Save prompts instantly** from Alfred
- **Search prompts** in real time with fuzzy matching
- **Copy & paste** a prompt directly into your editor
- **Lightweight storage** using local JSON
- **Designed for developers** who work with AI coding agents daily

## Keywords

| Keyword | Action |
|---------|--------|
| `s` | Search saved prompts |
| `p` | Save a new prompt |
| `clear` | Clear all saved prompts |

## Usage

### Save a prompt
```
p <your prompt text>
```
Press Enter to save.

### Search prompts
```
s <search query>
```
Select a result to copy it to clipboard.

### Clear all prompts
```
clear
```
Press Enter to confirm deletion.

## Installation

1. Download the `.alfredworkflow` file from [Releases](../../releases)
2. Double-click to install in Alfred
3. Start using with the keywords above

## Data Storage

Prompts are stored in `~/Documents/code-prompts.json` as a simple JSON array.

## Perfect For

- System prompts for coding agents
- Reusable instructions for ChatGPT / Claude / Copilot
- Development workflows where speed matters

## Requirements

- [Alfred](https://www.alfredapp.com/) with Powerpack
- Python 3 (included with macOS)

## License

MIT
