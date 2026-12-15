import sqlite3
from datetime import datetime


def create_database():
    connection = sqlite3.connect("documind.db")

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS chat_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT NOT NULL,
            answer TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


def save_chat(question, answer):
    connection = sqlite3.connect("documind.db")

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO chat_history (question, answer, created_at)
        VALUES (?, ?, ?)
    """, (question, answer, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))

    connection.commit()
    connection.close()


def get_chat_history():
    connection = sqlite3.connect("documind.db")

    cursor = connection.cursor()

    cursor.execute("""
        SELECT question, answer, created_at
        FROM chat_history
        ORDER BY id DESC
    """)

    history = cursor.fetchall()

    connection.close()

    return history