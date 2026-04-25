import sqlite3
from datetime import datetime

DB_NAME = "water_tracker.db"

def create_table():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS water_intake (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            intake_ml INTEGER NOT NULL,
            timestamp TEXT NOT NULL,
            date TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()


def log_water_intake(user_id, intake_ml):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    timestamp = datetime.now().isoformat()
    today = datetime.now().date().isoformat()

    cursor.execute('''
        INSERT INTO water_intake (user_id, intake_ml, timestamp, date)
        VALUES (?, ?, ?, ?)
    ''', (user_id, intake_ml, timestamp, today))

    conn.commit()
    conn.close()


def get_intake_history(user_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute('''
        SELECT intake_ml, timestamp, date
        FROM water_intake
        WHERE user_id = ?
    ''', (user_id,))

    results = cursor.fetchall()
    conn.close()

    return results


# Create table
create_table()