# Coffee Rating Application

A Flask and SQLite voting web application where every click increments a coffee item's vote count directly in SQLite (`UPDATE items SET votes = votes + 1 WHERE id = ?`), sorts the list by votes, highlights the current leader, and returns HTTP `404` for unknown item IDs.

## Project Structure

```text
coffee_rating_app/
├── app.py
├── requirements.txt
├── README.md
├── templates/
│   └── index.html
└── static/
    └── style.css
```

## Setup Steps

1. **Extract the ZIP archive** and open a terminal inside the `coffee_rating_app` directory:
   ```bash
   cd coffee_rating_app
   ```

2. **Create and activate a virtual environment**:
   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # macOS/Linux:
   source .venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   python -m pip install -r requirements.txt
   ```

## Run Steps

1. **Start the Flask server**:
   ```bash
   python app.py
   ```

2. **Open the app in your browser**:
   Visit `http://127.0.0.1:5000`.

3. **Test voting, sorting, persistence, and 404 handling**:
   - Click **Vote** multiple times on coffee items and confirm counts update from the server response, the list re-sorts by votes, and the top coffee is highlighted with the **Leader** badge.
   - Restart the Flask server (`Ctrl + C`, then `python app.py`) and refresh the page to confirm votes persist in SQLite (`coffee_ratings.db`).
   - Send a `POST` request to `/items/9999/vote` to verify a `404` JSON response is returned for a non-existent item.

## API Endpoints

- `GET /items` — Returns all coffee items sorted by `votes DESC, id ASC` along with leader metadata.
- `POST /items/<id>/vote` — Atomically increments `votes` by `1` in SQLite for `<id>` and returns updated sorted items (`200`), or returns `404` if `<id>` does not exist.

## Screenshot

Save your screenshot inside `coffee_rating_app` (for example, `screenshot.png`) and keep the link below:

![Coffee Rating Application Screenshot](screenshot.png)
