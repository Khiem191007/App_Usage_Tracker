# App Usage Tracker

A lightweight Windows screen-time tracker that monitors your active window every second and categorizes usage into **Study, Work, Entertainment, Social,** and **Gaming** — powered by a multi-tier AI classification pipeline.

## How Classification Works

Every active window is classified through 3 tiers in order:

```
1. Gemini API     → fast, accurate cloud-based classification
        ↓ (if unavailable)
2. Local LLaMA    → offline fallback using a local model
        ↓ (if unavailable)
3. Keyword Match  → rule-based fallback, always works
```

This means the tracker works even without an internet connection or API key.

## Features

- **Automatic categorization** — reads window title + process name to classify activity
- **Multi-tier AI pipeline** — Gemini API → local LLaMA → keyword matching
- **Per-app breakdown** — tracks time per app and per window title
- **Persistent storage** — data survives between sessions via JSON
- **Interactive & CLI modes** — menu-driven UI or scriptable command-line flags
- **Configurable** — adjust intervals, categories, and keywords in `config.py`

## Example Output

```
==================================================
CATEGORY USAGE SUMMARY
==================================================
STUDY           2h 14m 23s           ( 45.2%)
WORK            1h 32m 15s           ( 31.0%)
ENTERTAINMENT   0h 45m 30s           ( 15.3%)
SOCIAL          0h 18m 45s           (  6.3%)
OTHER           0h 5m  3s            (  1.7%)
--------------------------------------------------
TOTAL           5h 56m 16s

================================================================================
APP USAGE SUMMARY (with details)
================================================================================

VSCODE               1h 45m 10s           ( 35.4%)
  ├─ vscode | main.py                           0h 52m 30s       ( 49.8%)
  ├─ vscode | README.md                         0h 32m 40s       ( 31.0%)
```

## Project Structure

```
.
├── main.py            # Entry point — CLI args + interactive menu
├── tracker.py         # Core tracking engine (CategoryTracker)
├── ai_classifier.py   # Multi-tier AI classification pipeline
├── classifier.py      # Keyword-based classifier
├── windowreader.py    # Active window reader (win32gui + psutil)
├── storage.py         # JSON persistence layer
├── config.py          # Categories, keywords, and settings
├── .env               # API keys (not committed)
└── .env.example       # Template for environment variables
```

## Quick Start

### 1. Install dependencies

```bash
pip install psutil pywin32 python-dotenv
```

### 2. Set up environment

```bash
cp .env.example .env
```

Edit `.env` and add your API key (optional — falls back to keyword matching if not set):

```env
GEMINI_API_KEY=your_key_here
```

### 3. Run

```bash
python main.py
```

## CLI Options

```bash
python main.py                  # Interactive menu
python main.py --continuous     # Start tracking immediately
python main.py --track 30       # Track for 30 minutes then exit
python main.py --view           # Print current summary
python main.py --reset          # Clear all stored data
```

## AI Classification Setup

### Option A — Gemini API (recommended)

```bash
pip install google-genai
```

Add to `.env`:
```env
GEMINI_API_KEY=your_key_here
GEMINI_MODEL=gemini-2.5-flash   # optional, this is the default
```

Get a free key at https://aistudio.google.com/apikey

### Option B — Local LLaMA (offline)

```bash
pip install llama-cpp-python
```

Add to `.env`:
```env
LLAMA_MODEL_PATH=/path/to/your/model.bin
LLAMA_TEMPERATURE=0.1            # optional
LLAMA_MAX_TOKENS=10              # optional
```

### Option C — No setup needed

If neither API key nor local model is configured, the tracker automatically falls back to keyword matching. No extra steps required.

## Configuration

Edit `config.py` to customize behavior:

| Setting | Default | Description |
|---|---|---|
| `TRACK_INTERVAL` | `1` | How often to check active window (seconds) |
| `AUTO_SAVE_INTERVAL` | `10` | How often to auto-save data (seconds) |
| `MIN_TRACK_TIME` | `1` | Minimum seconds before recording a window switch |
| `IGNORE_EMPTY_TITLES` | `True` | Skip windows with no title |
| `DEBUG` | `True` | Print live tracking output |

### Default Categories & Keywords

| Category | Keywords |
|---|---|
| **study** | vscode, python, notion, leetcode, jupyter, tutorial, course... |
| **work** | excel, word, powerpoint, figma, teams |
| **entertainment** | youtube, netflix, tiktok, twitch |
| **social** | discord, facebook, messenger, instagram |
| **game** | valorant, steam, minecraft, cs2, league... |
| **other** | anything not matched above |

Add or remove keywords freely in `config.py`.

## Data Storage

All data is saved to `app_usage.json`:

```json
{
    "categories": {
        "study": 8063.45,
        "work": 5535.23,
        "entertainment": 2730.50
    },
    "apps": {
        "vscode": {
            "total": 6320.10,
            "activities": {
                "vscode | main.py": 3150.50,
                "vscode | README.md": 1960.40
            }
        }
    }
}
```

Values are in seconds.

## Requirements

- Windows only (uses `win32gui` and `win32process`)
- Python 3.7+

## License

MIT