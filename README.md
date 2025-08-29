# File Read & Write — Basic Python Examples

A tiny beginner-friendly repository showing two simple Python scripts:

- `file_read_write.py` — reads a file and writes a modified copy (simple modification: `upper()`).
- `error_handling_basic.py` — shows basic error handling when opening a file.

---

## Contents

- `file_read_write.py` — basic file read/write + simple modification
- `error_handling_basic.py` — asks for filename and handles common errors
- `README.md` — this file

---

## Why this repo?

This is a minimal learning project for beginners who want to:
- Learn how to read and write files in Python.
- See basic error handling (file not found, permission errors, directories).
- Copy, run and modify working examples quickly.

---

## Requirements

- Python 3.x installed.
- A terminal or command prompt.
- Optional: git (for pushing to GitHub).

---

## Usage

### 1. `file_read_write.py`

What it does:
- Prompts for a filename.
- Reads the whole file.
- Writes a new file with `.modified` appended to the original filename.
- The example modification used here is `data.upper()` — everything becomes uppercase.

How to run:
```bash
python3 file_read_write_basic.py
# or on Windows if python is mapped to python:
python file_read_write_basic.py
