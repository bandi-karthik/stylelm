import sqlite3
from typing import Optional


class System:
    def __init__(self, database_name: str = "lab.db"):
        self.conn = sqlite3.connect(database_name)
        self.conn.execute("PRAGMA foreign_keys = ON;")
        self.cur = self.conn.cursor()
        self._create_tables()

        self.student_mapper = lambda row: {
            "id": row[0],
            "year_enrolled": row[1],
            "department": row[2],
            "advisor_id": row[3],
        }

        self.advisor_mapper = lambda row: {
            "id": row[0],
            "name": row[1],
            "department": row[2],
        }

    def _create_tables(self) -> None:
        self.cur.execute("""
            CREATE TABLE IF NOT EXISTS advisors (
                id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                department TEXT NOT NULL
            );
        """)
        self.cur.execute("""
            CREATE TABLE IF NOT EXISTS phd_students (
                id TEXT PRIMARY KEY,
                year_enrolled INTEGER NOT NULL,
                department TEXT NOT NULL,
                advisor_id TEXT,
                FOREIGN KEY (advisor_id) REFERENCES advisors(id) ON DELETE SET NULL
            );
        """)
        self.conn.commit()

    def __del__(self):
        self.conn.close()

    def get_student_profile(self, id: str) -> Optional[dict]:
        self.cur.execute("SELECT * FROM phd_students WHERE id = ?", (id,))
        row = self.cur.fetchone()
        return self.student_mapper(row) if row else None

    def get_advisor_profile(self, id: str) -> Optional[dict]:
        self.cur.execute("SELECT * FROM advisors WHERE id = ?", (id,))
        row = self.cur.fetchone()
        return self.advisor_mapper(row) if row else None
