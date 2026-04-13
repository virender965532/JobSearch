# AI Tools Hub

Flask web application that hosts multiple agentic AI tools (job application automation, email intelligence, debate, stock picker, and related workflows). Configuration is loaded from a `.env` file via `python-dotenv`.

## Prerequisites

- **Python** 3.10+ (3.11 recommended for compatibility with dependencies)
- **pip** (up to date)
- Optional: **Node.js** + **npm** if you use `nodemon` for file watching

## Quick start

### 1. Clone and enter the project

```bash
cd AI-Tools-Hub_old
```

### 2. Create and activate a virtual environment

**Windows (PowerShell)**

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
```

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

> `requirements.txt` is large and was compiled from project dependencies (see header comments in the file). Install may take several minutes.

### 4. Environment variables

Create a `.env` file in the project root (same folder as `app.py`). The app calls `load_dotenv()` on startup.

**Application (read in `app.py`)**

| Variable | Default | Description |
|----------|---------|-------------|
| `DEBUG` | `False` | Set to `true`, `1`, or `t` for Flask debug mode when using `python app.py` |
| `PORT` | `5000` | HTTP port when using `python app.py` |

Individual tools (OpenAI, SendGrid, CrewAI, Qdrant, etc.) may require additional keys—configure those in `.env` as needed for the features you use. Do not commit real secrets; `.env` is ignored by git. You can maintain a **`.env.example`** (no secrets) listing required variable names for teammates.

### 5. Run the app

**Option A — direct entrypoint (uses `DEBUG` and `PORT` from `.env`)**

```bash
python app.py
```

Then open **http://127.0.0.1:5000** (or the port you set).

**Option B — Flask CLI**

```bash
# Windows PowerShell
$env:FLASK_APP="app.py"
python -m flask run --debug

# macOS / Linux
export FLASK_APP=app.py
python -m flask run --debug
```

Default Flask URL: **http://127.0.0.1:5000** (use `--port` to change).

## Development workflow (hot reload)

**Recommended:** Flask’s reloader with debug mode.

```bash
# With .env: DEBUG=true
python app.py
```

Or:

```bash
python -m flask --app app.py run --debug
```

**Optional — `watchfiles`**

```bash
python -m pip install watchfiles
watchfiles "python -m flask --app app.py run --debug"
```

**Optional — `nodemon`**

```bash
npm install -g nodemon
nodemon --watch . --ext py,html,js,css,yaml,yml --exec "python -m flask --app app.py run --debug"
```

## Project layout (high level)

| Path | Purpose |
|------|---------|
| `app.py` | Flask application entrypoint and routes |
| `templates/` | Jinja2 HTML templates |
| `Constants/` | Hub metadata (e.g. tool listings) |
| `job_apply_pro/`, `superviouser/`, etc. | Tool-specific packages |
| `debate/` | Debate subproject (see `debate/README.md`) |
| `stock_picker_advance/` | Stock picker subproject (see `stock_picker_advance/README.md`) |
| `requirements.txt` | Pinned Python dependencies |

## Troubleshooting

- **PowerShell script execution:** If activation fails, run `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser` (admin rights not always required for CurrentUser).
- **Heavy install:** Use a fresh venv; on failure, retry after `python -m pip install --upgrade pip setuptools wheel`.
- **Port in use:** Set `PORT` in `.env` or use `python -m flask run --port 8000`.

## License

Add your license here if applicable.
