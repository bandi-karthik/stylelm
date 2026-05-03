class System:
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
