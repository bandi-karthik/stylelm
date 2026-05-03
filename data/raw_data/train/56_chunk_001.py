import sqlite3
from typing import Optional, List


class System:
    def __init__(self):
        # Connect to the SQLite database
        self.conn = sqlite3.connect('lab.db')
        self.conn.execute("PRAGMA foreign_keys = ON;")

        self.cur = self.conn.cursor()
        self.cur.execute('''
                CREATE TABLE IF NOT EXISTS advisors (
                    id TEXT PRIMARY KEY,
                    name TEXT NOT NULL,
                    department TEXT NOT NULL
                );
            ''')

        self.cur.execute('''
            CREATE TABLE IF NOT EXISTS phd_students (
                id TEXT PRIMARY KEY,
                year_enrolled INTEGER NOT NULL,
                department TEXT NOT NULL,
                advisor_id TEXT,
                FOREIGN KEY (advisor_id) REFERENCES advisors(id) ON DELETE SET NULL
            );
        ''')
        self.conn.commit()

        # You can use the following mappers to convert rows to dictionaries
        # for the students and advisors
        self.student_mapper = lambda row: {
            'id': row[0],
            'year_enrolled': row[1],
            'department': row[2],
            'advisor_id': row[3]
        }

        self.advisor_mapper = lambda row: {
            'id': row[0],
            'name': row[1],
            'department': row[2]
        }

    def __del__(self):
        self.conn.close()

    ############## DO NOT MODIFY THIS PART ################
    def get_student_profile(self, id: str) -> Optional[dict]:
        """Returns the profile of a student by ID."""
        self.cur.execute('''
            SELECT * FROM phd_students WHERE id = ?
        ''', (id,))
        row = self.cur.fetchone()
        if row:
            return self.student_mapper(row)
        return None
    
    def get_advisor_profile(self, id: str) -> Optional[dict]:
        """Returns the profile of an advisor by ID."""
        self.cur.execute('''
            SELECT * FROM advisors WHERE id = ?
        ''', (id,))
        row = self.cur.fetchone()
        if row:
            return self.advisor_mapper(row)
        return None
    ########################################################
