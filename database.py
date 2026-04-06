import sqlite3


conn = sqlite3.connect("tickets.db", check_same_thread=False)
cursor = conn.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS tickets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    description TEXT,
    category TEXT,
    summary TEXT,
    severity TEXT,
    resolution_path TEXT,
    sentiment TEXT,
    department TEXT,
    priority TEXT,
    employee TEXT,
    confidence REAL,
    estimated_time TEXT,
    status TEXT,
    feedback TEXT,
    created_at TIMESTAMP DEFAULT 
    CURRENT_TIMESTAMP,
    auto_reply TEXT
)
""")
try:
    cursor.execute("ALTER TABLE tickets ADD COLUMN auto_reply TEXT")
except:
    pass
try:
    cursor.execute("ALTER TABLE tickets ADD COLUMN priority TEXT")
except:
    pass


conn.commit()
