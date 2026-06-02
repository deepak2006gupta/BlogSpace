# BlogSpace

BlogSpace is a small, beginner-friendly Flask blog app with CRUD (create/read/update/delete) functionality. It uses SQLite for storage and Bootstrap for the UI so you can run and deploy it quickly.

Quick overview
- Small Flask app (single-module) using SQLite (file-based DB) for simplicity
- Bootstrap 5 for responsive frontend
- Useful for learning Flask routing, templates, and basic persistence

Features
- List, search, view, create, edit, and delete posts
- Auto-creates the `blog.db` SQLite file on first run
- Basic form validation and friendly flash messages

Tech stack
- Python 3.11+
- Flask
- SQLite
- Bootstrap 5

Quick start (local)
1. Create and activate a virtualenv (recommended):

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the app:

```bash
python app.py
```

4. Open: http://127.0.0.1:5000

Configuration
- `SECRET_KEY` and `DATABASE` may be set via environment variables. By default the app uses a development secret and stores `blog.db` inside the project directory.

Example (Windows PowerShell):

```powershell
$env:SECRET_KEY = "your-secret"
$env:DATABASE = "C:\path\to\blog.db"  # optional
python app.py
```

Project structure

```
BlogSpace/
  app.py           # main Flask app and routes
  wsgi.py          # WSGI entrypoint for hosts (exposes `application`)
  requirements.txt
  README.md
  static/          # css, images
  templates/       # Jinja2 templates
  blog.db          # created automatically on first run (SQLite)
```

Deploying to PythonAnywhere (simple, supports SQLite)
1. Push your repo to GitHub (or make the project available on PythonAnywhere). Example:

```bash
git add .
git commit -m "Prepare for deployment"
git push origin main
```

2. On PythonAnywhere:
- Create an account and go to the **Web** tab → **Add a new web app**
- Choose **Manual configuration** and the correct Python version
- Set the **Source code** directory to your cloned repo path
- Set the **Virtualenv** path and install dependencies in that virtualenv:

```bash
python3 -m venv ~/venv-blog
source ~/venv-blog/bin/activate
pip install -r /home/yourusername/your-repo/requirements.txt
```

- Configure the WSGI file to import `application` from `wsgi.py` (our project includes `wsgi.py`).
- Map static files: URL `/static` -> `/home/yourusername/your-repo/static`
- Reload the web app in the PythonAnywhere Web UI.

Notes
- SQLite is fine for learning and small projects; for production use a managed database (Postgres). If you switch to Postgres you'll need to update the DB code and connection handling.
- If you prefer Render/Railway, I can add a `Procfile` and `gunicorn` config.

Contributing
- Fixes, improvements, and UI tweaks are welcome. Open a PR or issue on the repo.

License
- MIT-style (add your preferred license file if you want to publish this project).

If you want I can: create a `Procfile` + `gunicorn` entry for Render, or prepare step-by-step screenshots for PythonAnywhere. Which do you prefer next?
