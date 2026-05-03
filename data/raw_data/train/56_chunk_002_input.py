from typing import List, Optional


class System:
    def _advisor_exists(self, advisor_id: str) -> bool:
        self.cur.execute("SELECT 1 FROM advisors WHERE id = ?", (advisor_id,))
        return self.cur.fetchone() is not None

    def _student_exists(self, student_id: str) -> bool:
        self.cur.execute("SELECT 1 FROM phd_students WHERE id = ?", (student_id,))
        return self.cur.fetchone() is not None

    def add_student(self, id: str, year_enrolled: int, department: str, advisor_id: Optional[str]) -> None:
        if advisor_id is not None and not self._advisor_exists(advisor_id):
            raise RuntimeError

        self.cur.execute(
            "INSERT INTO phd_students(id, year_enrolled, department, advisor_id) VALUES (?, ?, ?, ?)",
            (id, year_enrolled, department, advisor_id),
        )
        self.conn.commit()

    def add_advisor(self, id: str, name: str, department: str) -> None:
        self.cur.execute(
            "INSERT INTO advisors(id, name, department) VALUES (?, ?, ?)",
            (id, name, department),
        )
        self.conn.commit()

    def remove_student(self, id: str) -> None:
        if not self._student_exists(id):
            raise RuntimeError

        self.cur.execute("DELETE FROM phd_students WHERE id = ?", (id,))
        self.conn.commit()

    def remove_advisor(self, id: str) -> None:
        if not self._advisor_exists(id):
            raise RuntimeError

        self.cur.execute("DELETE FROM advisors WHERE id = ?", (id,))
        self.conn.commit()

    def _fetch_students(self, query: str, parameter) -> List[dict]:
        self.cur.execute(query, (parameter,))
        return [self.student_mapper(row) for row in self.cur.fetchall()]

    def get_students_by_year(self, year: int) -> List[dict]:
        return self._fetch_students("SELECT * FROM phd_students WHERE year_enrolled = ?", year)

    def get_students_by_advisor(self, advisor_id: str) -> List[dict]:
        return self._fetch_students("SELECT * FROM phd_students WHERE advisor_id = ?", advisor_id)
