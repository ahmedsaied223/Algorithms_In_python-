# Algorithms in Python

A collection of algorithm implementations in Python. Each `.py` file is a standalone script, and `main.py` runs all of them in one go.

## Requirements

- Python 3.10 or newer (the runner uses modern type hints)
- No third-party packages are required to run `main.py`

Check your version:

```bash
python3 --version
```

## Setup

From the project folder, create and activate a virtual environment.

**Using `uv`**

```bash
uv venv
source .venv/bin/activate
```

**Using standard `venv`**

```bash
python3 -m venv .venv
source .venv/bin/activate        # macOS / Linux
.venv\Scripts\activate           # Windows
```

If the project has a `requirements.txt`, install it:

```bash
pip install -r requirements.txt
```

## Running all the files

```bash
python main.py
```

`main.py` finds every `.py` file in the same folder, runs each one in its own process in alphabetical order, and prints a PASS/FAIL summary at the end.

### Options

| Option | What it does |
| --- | --- |
| `--stop-on-error` | Stop at the first script that fails |
| `--timeout N` | Kill any script that runs longer than `N` seconds |

Examples:

```bash
python main.py --stop-on-error
python main.py --timeout 60
python main.py --stop-on-error --timeout 30
```

If you use `uv`, you can also run it with:

```bash
uv run main.py
```

### What gets skipped

- `main.py` itself
- Any file whose name starts with an underscore (e.g. `__init__.py`, `_helpers.py`)
- Files in subfolders (only the top-level folder is scanned)

### Exit codes

- `0`: every script ran successfully
- `1`: at least one script failed or timed out

## Running a single file

```bash
python path/to/script.py
```

## Running from PyCharm

1. Open **Settings → Project → Python Interpreter** and make sure a valid interpreter is selected.
2. Right-click `main.py` and choose **Run 'main'**.

## Troubleshooting

**`Failed to spawn ... .venv/bin/python: No such file or directory`**
The virtual environment is broken, usually after a Python upgrade or after moving the project. Recreate it:

```bash
rm -rf .venv
uv venv
```

**`python: command not found`**
Use `python3` instead of `python`.

**A script hangs**
Run with a timeout so it gets killed automatically:

```bash
python main.py --timeout 60
```

**A script reads input from the keyboard**
Scripts that call `input()` will wait for you to type. Add a timeout or exclude them by renaming them with a leading underscore.
