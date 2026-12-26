
from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import os

app = Flask(__name__)

# Database path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE = os.path.join(BASE_DIR, "events.db")


# Database connection
def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# Create database table
def init_db():
    conn = get_db_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            date TEXT NOT NULL,
            venue TEXT NOT NULL,
            budget REAL NOT NULL
        )
    """)

    conn.commit()
    conn.close()


# Initialize database when application loads
init_db()


# Dashboard
@app.route("/")
def home():
    conn = get_db_connection()

    events = conn.execute(
        "SELECT * FROM events ORDER BY id DESC"
    ).fetchall()

    total_events = len(events)
    total_budget = sum(event["budget"] for event in events)

    conn.close()

    return render_template(
        "index.html",
        events=events,
        total_events=total_events,
        total_budget=total_budget
    )


# Add event
@app.route("/add-event", methods=["GET", "POST"])
def add_event():

    if request.method == "POST":

        name = request.form["name"]
        date = request.form["date"]
        venue = request.form["venue"]
        budget = request.form["budget"]

        conn = get_db_connection()

        conn.execute(
            """INSERT INTO events (name, date, venue, budget)
               VALUES (?, ?, ?, ?)""",
            (name, date, venue, budget)
        )

        conn.commit()
        conn.close()

        return redirect(url_for("home"))

    return render_template("add_event.html")


if __name__ == "__main__":
    app.run(debug=False)
