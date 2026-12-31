# Attendance Tracker

A small, typed Python module that tracks student class attendance, checks exam eligibility against a minimum percentage (`75%`), and exports validated records to JSON via an injected writer function.

## Setup (Fresh Clone)

```bash
python -m venv .venv
# Windows (PowerShell)
.\.venv\Scripts\Activate.ps1
# macOS / Linux
source .venv/bin/activate

python -m pip install -r requirements.txt