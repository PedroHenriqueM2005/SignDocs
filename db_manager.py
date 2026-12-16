import sqlite3
import os
import time
from config import DB_PATH, MAX_RECENT_FILES


class DBManager:
    """Persistência do histórico de arquivos abertos."""
    def __init__(self, db_path: str = DB_PATH):
        self.db_path = db_path
        self._init_db()

    def _get_connection(self):
        return sqlite3.connect(self.db_path)

    def _init_db(self):
        with self._get_connection() as conn:
            conn.execute("""CREATE TABLE IF NOT EXISTS recent_files (
                id INTEGER PRIMARY KEY AUTOINCREMENT, path TEXT UNIQUE NOT NULL,
                name TEXT NOT NULL, doc_type TEXT, page_count INTEGER, last_opened REAL NOT NULL
            )""")

    def add_or_update_recent(self, path, name, doc_type, page_count):
        try:
            with self._get_connection() as conn:
                conn.execute("""INSERT INTO recent_files (path,name,doc_type,page_count,last_opened)
                    VALUES (?,?,?,?,?) ON CONFLICT(path) DO UPDATE SET
                    name=excluded.name, doc_type=excluded.doc_type,
                    page_count=excluded.page_count, last_opened=excluded.last_opened""",
                    (path, name, doc_type, page_count, time.time()))
        except sqlite3.Error as exc:
            raise RuntimeError(f"Erro ao salvar histórico: {exc}") from exc

    def get_recent_files(self, limit=MAX_RECENT_FILES):
        with self._get_connection() as conn:
            rows = conn.execute("""SELECT path,name,doc_type,page_count,last_opened
                FROM recent_files ORDER BY last_opened DESC LIMIT ?""", (limit,)).fetchall()
        return [row for row in rows if os.path.exists(row[0])]

    def remove_recent(self, path):
        with self._get_connection() as conn:
            conn.execute("DELETE FROM recent_files WHERE path = ?", (path,))

    def clear_all(self):
        with self._get_connection() as conn:
            conn.execute("DELETE FROM recent_files")
