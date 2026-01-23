# Cyber Escape (Flask)

A small Flask-based capture-the-flag style web app with short cybersecurity puzzles.

## Quick start

1. Create and activate a virtual environment:

```bash
python -m venv .venv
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

The app will be available at `http://127.0.0.1:5000`.

## Project layout

- `app.py` — Flask application and routes
- `puzzles.py` — List of puzzles used by the app
- `templates/` — Jinja2 templates (`base.html`, `index.html`, `level.html`, `win.html`)
- `static/style.css` — Stylesheet
- `tests/` — (optional) pytest tests

## Adding puzzles

Each puzzle in `puzzles.py` should be a dict with at least the following keys:

```py
{
  "id": 1,
  "title": "Example",
  "prompt": "Question or challenge text",
  "answer": "EXPECTED_ANSWER",
  "hint": "Optional hint"
}
```

IDs must be unique integers. Answers are compared case-insensitively in the app.


