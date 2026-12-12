# How to run on Windows

Install Python 3.13 and Poetry. Open PowerShell in the folder containing `pyproject.toml` and run:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
poetry install --no-root
poetry run python main.py
```