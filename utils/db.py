import sqlite3
from pathlib import Path

DB_PATH = Path("bot_data.sqlite3")


def init_db():
    try:
        with sqlite3.connect(DB_PATH) as conn:
            cur = conn.cursor()
            cur.execute("""
                CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY,
                telegram_id INTEGER UNIQUE,
                name TEXT,
                phone TEXT,
                lang TEXT)
            """),
            cur.execute("""
             CREATE TABLE IF NOT EXISTS cart (
                    id INTEGER PRIMARY KEY,
                    user_id INTEGER,
                    item TEXT,
                    quantity INTEGER
                )
            """)
            conn.commit()
            
    except sqlite3.Error as e:
        print(f"Database error: {e}")


def add_user(telegram_id, name=None, phone=None, lang=None):
    try:
        with sqlite3.connect(DB_PATH) as conn:
            cur = conn.cursor()
            cur.execute("""
                INSERT OR IGNORE INTO users (telegram_id, name, phone, lang) 
                VALUES (?,?,?,?)""",
                (telegram_id, name, phone, lang)),
            cur.execute("""
                UPDATE users SER name=?, phone=?, lang=? WHERE telegram_id=?""",
                (name, phone, lang, telegram_id))
            conn.commit()

    except sqlite3.Error as e:
        print(f"Database error: {e}")


def get_user(telegram_id):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute(
        "SELECT telegram_id, name, phone, lang FROM users WHERE telegram_id=?",
        (telegram_id,)
    )
    r = cur.fetchone()
    conn.close()
    return r



