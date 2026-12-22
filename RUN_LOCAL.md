# Run CampusSync locally on Windows

CampusSync runs from the VS Code integrated PowerShell terminal. GitHub Copilot is
not required to create the environment, run checks, connect to the database, or
start Django.

## First-time setup

Open the CampusSync folder in VS Code, choose **Terminal → New Terminal**, and
run these commands from the repository root:

```powershell
py -3.12 --version
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

The workspace is configured to use `.venv\Scripts\python.exe`. If the Python
extension has not selected it yet, run **Python: Select Interpreter** from the
Command Palette and choose that interpreter.

## Start the application

In a new VS Code PowerShell terminal:

```powershell
.\.venv\Scripts\Activate.ps1
python --version
python manage.py check
python manage.py runserver
```

Open <http://127.0.0.1:8000/>. Stop the development server with `Ctrl+C`.

Activation is optional; the project can also be run directly through its
interpreter:

```powershell
.\.venv\Scripts\python.exe manage.py check
.\.venv\Scripts\python.exe manage.py runserver
```

## Database configuration

The project reads connection settings from the root `.env` file. Keep that file
local and never commit it or share its credential values.

- For the local MySQL server, use `DB_HOST=127.0.0.1` and `DB_PORT=3306`, with
  your existing database name and credentials. Loopback hosts use Django's
  standard MySQL backend and the installed PyMySQL driver.
- A non-loopback `DB_HOST` continues to use the TiDB backend and its CA
  certificate configuration.
- To use the local SQLite database instead, remove or comment out `DB_HOST`.

Check which backend Django selected and inspect migration status without
changing the database:

```powershell
python -c "from django.conf import settings; print(settings.DATABASES['default']['ENGINE'])"
python manage.py showmigrations
```

Run `python manage.py migrate` only when you intentionally need to apply pending
migrations to the database selected by `.env`.

## If PowerShell cannot activate the environment

Use the direct interpreter commands above. This avoids changing PowerShell's
execution policy and still uses the project's installed dependencies.
