import sqlite3

DB_NAME = "library.db"

def get_connection():
    return sqlite3.connect(DB_NAME)


def initialize_database():
    conn = get_connection()

    # Login Table
    conn.execute("""
        CREATE TABLE IF NOT EXISTS login (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT,
            password TEXT
        )
    """)

    # Default admin
    cursor = conn.execute(
        "SELECT * FROM login WHERE username='admin' AND password='admin'"
    )
    if cursor.fetchone() is None:
        conn.execute(
            "INSERT INTO login (username, password) VALUES ('admin','admin')"
        )

    # Book Table
    conn.execute("""
        CREATE TABLE IF NOT EXISTS book_info (
            id TEXT PRIMARY KEY,
            title TEXT,
            author TEXT,
            genre TEXT,
            copies INTEGER,
            location TEXT
        )
    """)

    # Issue Table
    conn.execute("""
        CREATE TABLE IF NOT EXISTS book_issued (
            book_id TEXT,
            student_id TEXT,
            issue_date DATE,
            return_date DATE,
            PRIMARY KEY (book_id, student_id)
        )
    """)

    conn.commit()
    conn.close()