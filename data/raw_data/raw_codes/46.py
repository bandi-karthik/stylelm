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
    
    # Implement the following methods
    def add_student(self, id: str, year_enrolled: int, department: str, advisor_id: Optional[str]) -> None:
        """Adds a new PhD student to the database."""
        # checking the advisor existance 
        if advisor_id is not None:
            self.cur.execute('''
                SELECT * FROM advisors WHERE id = ?
            ''', (advisor_id,))
            row = self.cur.fetchone()
            if not row:
                raise RuntimeError
            else:
                self.cur.execute('insert into phd_students(id,year_enrolled,department,advisor_id) values(?,?,?,?)',(id,year_enrolled,department,advisor_id))
                self.conn.commit()
        else:
            self.cur.execute('insert into phd_students(id,year_enrolled,department,advisor_id) values(?,?,?,?)',(id,year_enrolled,department,advisor_id))
            self.conn.commit()

    def add_advisor(self, id: str, name: str, department: str) -> None:
        """Adds a new advisor to the database."""
        self.cur.execute('insert into advisors(id,name,department) values(?,?,?)',(id,name,department))
        self.conn.commit()

    def remove_student(self, id: str) -> None:
        """Removes a student from the database by ID."""
        self.cur.execute('SELECT * FROM phd_students WHERE id = ?', (id,))
        row = self.cur.fetchone()
        if not row:
            raise RuntimeError
        else:
            self.cur.execute('DELETE FROM phd_students WHERE id = ?', (id,))
            self.conn.commit()

    def remove_advisor(self, id: str) -> None:
        """Removes an advisor from the database by ID"""
        self.cur.execute('SELECT * FROM advisors WHERE id = ?', (id,))
        row = self.cur.fetchone()
        if not row:
            raise RuntimeError
        else:
            self.cur.execute('DELETE FROM advisors WHERE id = ?', (id,))
            self.conn.commit()
    
    def get_students_by_year(self, year: int) -> List[dict]:
        """Returns a list of students who enrolled in the specified year."""
        answer =[]
        self.cur.execute('select * from phd_students where year_enrolled = ?',(year,))
        row = self.cur.fetchall()
        for i in row:
            answer.append(self.student_mapper(i))
        return answer

    def get_students_by_advisor(self, advisor_id: str) -> List[dict]:
        """Returns a list of studen advised by the given advisor."""
        answer =[]
        self.cur.execute('select * from phd_students where advisor_id = ?',(advisor_id,))
        row = self.cur.fetchall()
        for i in row:
            answer.append(self.student_mapper(i))
        return answer

    def change_advisor(self, student_id: str, new_advisor_id: Optional[str]) -> None:
        """Updates a student's advisor. Set to None to remove advisor."""

        self.cur.execute('select * from phd_students where id = ?', (student_id,))
        row = self.cur.fetchone()
        if not row:
            raise RuntimeError
        if new_advisor_id is not None:
            self.cur.execute('select * FROM advisors WHERE id = ?', (new_advisor_id,))
            row = self.cur.fetchone()
            if not row:
                raise RuntimeError
        if new_advisor_id is not None:
            # department is 3rd column with index 2
            self.cur.execute('update phd_students set advisor_id = ?, department = ? WHERE id = ?',(new_advisor_id, row[2], student_id))
            self.conn.commit()
        else:
            self.cur.execute("update phd_students set advisor_id = NULL where id = ?", (student_id,))
            self.conn.commit()
        

        