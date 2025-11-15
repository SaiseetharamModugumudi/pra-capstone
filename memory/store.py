import sqlite3
from datetime import datetime

class MemoryStore:
    def __init__(self, db_path='memory.db'):
        self.conn = sqlite3.connect(db_path, check_same_thread=False)
        self._init_tables()

    def _init_tables(self):
        cur = self.conn.cursor()
        cur.execute('''CREATE TABLE IF NOT EXISTS long_memory (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        key TEXT,
                        value TEXT,
                        created_at TEXT)''')
        self.conn.commit()

    def save(self, key, value):
        cur = self.conn.cursor()
        cur.execute('INSERT INTO long_memory (key, value, created_at) VALUES (?, ?, ?)',
                    (key, value, datetime.utcnow().isoformat()))
        self.conn.commit()

    def query(self, key):
        cur = self.conn.cursor()
        cur.execute('SELECT value FROM long_memory WHERE key = ? ORDER BY created_at DESC', (key,))
        return [r[0] for r in cur.fetchall()]
