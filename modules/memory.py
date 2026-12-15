
import sqlite3
from pathlib import Path
from datetime import datetime


# Locate project directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Database directory and file
DATABASE_DIR = PROJECT_ROOT / "database"
DATABASE_FILE = DATABASE_DIR / "chat_history.db"


def initialize_database():
    """
    Create the database and conversation table
    if they do not already exist.
    """

    DATABASE_DIR.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(DATABASE_FILE)

    try:
        cursor = connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS chat_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_question TEXT NOT NULL,
                ai_response TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)

        connection.commit()

    finally:
        connection.close()


def save_conversation(user_question, ai_response):
    """
    Save a user's question and AI response.
    """

    if not user_question or not ai_response:
        raise ValueError("Question and response cannot be empty.")

    connection = sqlite3.connect(DATABASE_FILE)

    try:
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO chat_history (
                user_question,
                ai_response,
                created_at
            )
            VALUES (?, ?, ?)
        """, (
            user_question,
            ai_response,
            datetime.now().isoformat(timespec="seconds")
        ))

        connection.commit()

    finally:
        connection.close()


def get_conversation_history(limit=10):
    """
    Retrieve the most recent conversations.
    """

    if limit < 1:
        raise ValueError("Limit must be at least 1.")

    connection = sqlite3.connect(DATABASE_FILE)
    connection.row_factory = sqlite3.Row

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT id, user_question, ai_response, created_at
            FROM chat_history
            ORDER BY id DESC
            LIMIT ?
        """, (limit,))

        conversations = [
            dict(row) for row in cursor.fetchall()
        ]

        return conversations

    finally:
        connection.close()


def clear_conversation_history():
    """
    Delete all saved conversations.
    """

    connection = sqlite3.connect(DATABASE_FILE)

    try:
        cursor = connection.cursor()

        cursor.execute("DELETE FROM chat_history")

        connection.commit()

    finally:
        connection.close()
