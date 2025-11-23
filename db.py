import sqlite3
conn = sqlite3.connect('todo.db', check_same_thread=False)
cur = conn.cursor()

# cur.executescript("""
# DROP TABLE IF EXISTS todo;
# CREATE TABLE IF NOT EXISTS todo(
#     id INTEGER PRIMARY KEY AUTOINCREMENT,
#     user_id INTEGER,
#     task_text TEXT,
#     status TEXT
#     );
# """)

conn.commit()
