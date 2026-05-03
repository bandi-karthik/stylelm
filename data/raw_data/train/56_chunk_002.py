class System:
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
