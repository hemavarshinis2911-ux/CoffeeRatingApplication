import os
import sqlite3
from flask import Flask, jsonify, render_template

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "coffee_ratings.db")

INITIAL_COFFEES = [
    ("Espresso", 0),
    ("Cappuccino", 0),
    ("Latte", 0),
    ("Americano", 0),
    ("Cold Brew", 0),
    ("Mocha", 0),
]


def get_db_connection():
    conn = sqlite3.connect(DB_PATH, timeout=10.0)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_db_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL UNIQUE,
                votes INTEGER NOT NULL DEFAULT 0
            )
            """
        )
        count = conn.execute("SELECT COUNT(*) AS cnt FROM items").fetchone()["cnt"]
        if count == 0:
            conn.executemany(
                "INSERT INTO items (name, votes) VALUES (?, ?)",
                INITIAL_COFFEES,
            )
        conn.commit()


def fetch_sorted_items(conn):
    rows = conn.execute(
        "SELECT id, name, votes FROM items ORDER BY votes DESC, id ASC"
    ).fetchall()
    top_votes = rows[0]["votes"] if rows else 0
    items = []
    for row in rows:
        is_leader = top_votes > 0 and row["votes"] == top_votes
        items.append(
            {
                "id": row["id"],
                "name": row["name"],
                "votes": row["votes"],
                "is_leader": is_leader,
            }
        )
    return items, top_votes


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/items", methods=["GET"])
def get_items():
    with get_db_connection() as conn:
        items, top_votes = fetch_sorted_items(conn)
    return jsonify({"items": items, "top_votes": top_votes}), 200


@app.route("/items/<int:item_id>/vote", methods=["POST"])
def vote_item(item_id):
    with get_db_connection() as conn:
        cursor = conn.execute(
            "UPDATE items SET votes = votes + 1 WHERE id = ?",
            (item_id,),
        )
        if cursor.rowcount == 0:
            conn.rollback()
            return jsonify({"error": f"Coffee item with id {item_id} not found."}), 404

        conn.commit()
        updated_row = conn.execute(
            "SELECT id, name, votes FROM items WHERE id = ?",
            (item_id,),
        ).fetchone()
        items, top_votes = fetch_sorted_items(conn)

    return jsonify(
        {
            "voted_item": {
                "id": updated_row["id"],
                "name": updated_row["name"],
                "votes": updated_row["votes"],
            },
            "items": items,
            "top_votes": top_votes,
        }
    ), 200


init_db()

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
