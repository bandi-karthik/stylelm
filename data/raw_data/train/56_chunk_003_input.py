from typing import Optional


class System:
    def _get_advisor_department(self, advisor_id: str) -> str:
        self.cur.execute("SELECT department FROM advisors WHERE id = ?", (advisor_id,))
        row = self.cur.fetchone()
        if row is None:
            raise RuntimeError
        return row[0]

    def change_advisor(self, student_id: str, new_advisor_id: Optional[str]) -> None:
        self.cur.execute("SELECT 1 FROM phd_students WHERE id = ?", (student_id,))
        if self.cur.fetchone() is None:
            raise RuntimeError

        if new_advisor_id is None:
            self.cur.execute(
                "UPDATE phd_students SET advisor_id = NULL WHERE id = ?",
                (student_id,),
            )
        else:
            advisor_department = self._get_advisor_department(new_advisor_id)
            self.cur.execute(
                "UPDATE phd_students SET advisor_id = ?, department = ? WHERE id = ?",
                (new_advisor_id, advisor_department, student_id),
            )

        self.conn.commit()
