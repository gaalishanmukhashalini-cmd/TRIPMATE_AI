"""
SQLite Database Module for TripMate AI
--------------------------------------
Manages database initialization, destination seeding, and CRUD operations
for trip requests, user preferences, and generated itineraries.
"""

import json
import os
import sqlite3
from datetime import datetime

from research_agent import DESTINATIONS_CATALOG

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_DIR = os.path.join(BASE_DIR, "database")
DB_PATH = os.path.join(DB_DIR, "tripmate.db")


def get_db_connection():
    """Return a SQLite connection with dictionary-like row access."""
    os.makedirs(DB_DIR, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def init_db():
    """
    Create required SQLite tables if they do not exist and seed
    the 10 sample Indian destinations on first initialization.
    Returns True if destinations were freshly seeded.
    """
    conn = get_db_connection()
    cursor = conn.cursor()

    # 1. Destinations table
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS destinations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE NOT NULL,
            state TEXT NOT NULL,
            tagline TEXT NOT NULL,
            description TEXT NOT NULL,
            best_time TEXT NOT NULL,
            image TEXT NOT NULL,
            tags_json TEXT NOT NULL,
            avg_daily_cost INTEGER NOT NULL,
            attractions_json TEXT NOT NULL,
            highlights_json TEXT NOT NULL
        );
        """
    )

    # 2. Trip requests table
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS trip_requests (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            starting_location TEXT NOT NULL,
            destination TEXT NOT NULL,
            travel_date TEXT NOT NULL,
            num_days INTEGER NOT NULL,
            num_travellers INTEGER NOT NULL,
            budget_inr REAL NOT NULL,
            accommodation_pref TEXT NOT NULL,
            created_at TEXT NOT NULL
        );
        """
    )

    # 3. User preferences table (many preferences per trip)
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS user_preferences (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            trip_id INTEGER NOT NULL,
            preference_name TEXT NOT NULL,
            FOREIGN KEY (trip_id) REFERENCES trip_requests(id) ON DELETE CASCADE
        );
        """
    )

    # 4. Generated itineraries & multi-agent outputs table
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS generated_itineraries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            trip_id INTEGER NOT NULL,
            research_json TEXT NOT NULL,
            itinerary_json TEXT NOT NULL,
            budget_json TEXT NOT NULL,
            recommendations_json TEXT NOT NULL,
            agent_logs_json TEXT NOT NULL,
            support_greeting TEXT NOT NULL,
            created_at TEXT NOT NULL,
            FOREIGN KEY (trip_id) REFERENCES trip_requests(id) ON DELETE CASCADE
        );
        """
    )

    # Seed destinations if table is empty
    cursor.execute("SELECT COUNT(*) FROM destinations;")
    count = cursor.fetchone()[0]
    freshly_seeded = False

    if count == 0:
        freshly_seeded = True
        for dest in DESTINATIONS_CATALOG.values():
            cursor.execute(
                """
                INSERT INTO destinations (
                    name, state, tagline, description, best_time,
                    image, tags_json, avg_daily_cost, attractions_json, highlights_json
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    dest["name"],
                    dest["state"],
                    dest["tagline"],
                    dest["description"],
                    dest["best_time"],
                    dest["image"],
                    json.dumps(dest["tags"]),
                    dest["avg_daily_cost"],
                    json.dumps(dest["popular_attractions"]),
                    json.dumps(dest["highlights"]),
                ),
            )

    conn.commit()
    conn.close()
    return freshly_seeded


def get_all_destinations():
    """Fetch all seeded destinations from SQLite as clean Python dictionaries."""
    conn = get_db_connection()
    rows = conn.execute("SELECT * FROM destinations ORDER BY id ASC;").fetchall()
    conn.close()

    destinations = []
    for row in rows:
        destinations.append(
            {
                "id": row["id"],
                "name": row["name"],
                "state": row["state"],
                "tagline": row["tagline"],
                "description": row["description"],
                "best_time": row["best_time"],
                "image": row["image"],
                "tags": json.loads(row["tags_json"]),
                "avg_daily_cost": row["avg_daily_cost"],
                "popular_attractions": json.loads(row["attractions_json"]),
                "highlights": json.loads(row["highlights_json"]),
            }
        )
    return destinations


def save_trip_plan(trip_input, plan_result):
    """
    Save a trip request, its user preferences, and the multi-agent
    generated plan into SQLite. Returns the new trip_id.
    """
    conn = get_db_connection()
    cursor = conn.cursor()
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute(
        """
        INSERT INTO trip_requests (
            starting_location, destination, travel_date, num_days,
            num_travellers, budget_inr, accommodation_pref, created_at
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            trip_input["starting_location"],
            plan_result.get("canonical_destination", trip_input["destination"]),
            trip_input["travel_date"],
            int(trip_input["num_days"]),
            int(trip_input["num_travellers"]),
            float(trip_input["budget_inr"]),
            trip_input["accommodation_pref"],
            now_str,
        ),
    )
    trip_id = cursor.lastrowid

    # Save each preference
    for pref in trip_input.get("preferences", []):
        cursor.execute(
            "INSERT INTO user_preferences (trip_id, preference_name) VALUES (?, ?);",
            (trip_id, pref),
        )

    # Save generated itinerary & agent outputs
    cursor.execute(
        """
        INSERT INTO generated_itineraries (
            trip_id, research_json, itinerary_json, budget_json,
            recommendations_json, agent_logs_json, support_greeting, created_at
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            trip_id,
            json.dumps(plan_result["research"]),
            json.dumps(plan_result["itinerary"]),
            json.dumps(plan_result["budget"]),
            json.dumps(plan_result["recommendations"]),
            json.dumps(plan_result["agent_logs"]),
            plan_result["support_greeting"],
            now_str,
        ),
    )

    conn.commit()
    conn.close()
    return trip_id


def get_all_trips():
    """Return a list of all saved trip requests with summary budget and preferences."""
    conn = get_db_connection()
    rows = conn.execute(
        """
        SELECT tr.*, gi.budget_json, gi.research_json
        FROM trip_requests tr
        LEFT JOIN generated_itineraries gi ON gi.trip_id = tr.id
        ORDER BY tr.id DESC;
        """
    ).fetchall()

    trips = []
    for row in rows:
        pref_rows = conn.execute(
            "SELECT preference_name FROM user_preferences WHERE trip_id = ?;",
            (row["id"],),
        ).fetchall()
        preferences = [p["preference_name"] for p in pref_rows]
        budget = json.loads(row["budget_json"]) if row["budget_json"] else {}
        research = json.loads(row["research_json"]) if row["research_json"] else {}

        trips.append(
            {
                "id": row["id"],
                "starting_location": row["starting_location"],
                "destination": row["destination"],
                "travel_date": row["travel_date"],
                "num_days": row["num_days"],
                "num_travellers": row["num_travellers"],
                "budget_inr": int(row["budget_inr"]),
                "accommodation_pref": row["accommodation_pref"],
                "created_at": row["created_at"],
                "preferences": preferences,
                "estimated_cost": budget.get("total_estimated", 0),
                "within_budget": budget.get("within_budget", True),
                "image": research.get("image", "images/goa.jpg"),
            }
        )

    conn.close()
    return trips


def get_trip_by_id(trip_id):
    """Retrieve full details for a single saved trip plan by ID."""
    conn = get_db_connection()
    row = conn.execute(
        """
        SELECT tr.*, gi.research_json, gi.itinerary_json, gi.budget_json,
               gi.recommendations_json, gi.agent_logs_json, gi.support_greeting
        FROM trip_requests tr
        JOIN generated_itineraries gi ON gi.trip_id = tr.id
        WHERE tr.id = ?;
        """,
        (trip_id,),
    ).fetchone()

    if not row:
        conn.close()
        return None

    pref_rows = conn.execute(
        "SELECT preference_name FROM user_preferences WHERE trip_id = ?;",
        (trip_id,),
    ).fetchall()
    conn.close()

    return {
        "trip": {
            "id": row["id"],
            "starting_location": row["starting_location"],
            "destination": row["destination"],
            "travel_date": row["travel_date"],
            "num_days": row["num_days"],
            "num_travellers": row["num_travellers"],
            "budget_inr": int(row["budget_inr"]),
            "accommodation_pref": row["accommodation_pref"],
            "created_at": row["created_at"],
            "preferences": [p["preference_name"] for p in pref_rows],
        },
        "plan": {
            "research": json.loads(row["research_json"]),
            "itinerary": json.loads(row["itinerary_json"]),
            "budget": json.loads(row["budget_json"]),
            "recommendations": json.loads(row["recommendations_json"]),
            "agent_logs": json.loads(row["agent_logs_json"]),
            "support_greeting": row["support_greeting"],
        },
    }


def delete_trip(trip_id):
    """Delete a saved trip request (cascades to preferences and itinerary)."""
    conn = get_db_connection()
    conn.execute("DELETE FROM trip_requests WHERE id = ?;", (trip_id,))
    conn.commit()
    conn.close()
