from typing import List


def attendance_file_name(lecture_name: str) -> str:
    return f"{lecture_name}.txt"


def create_file(lecture_name: str) -> None:
    """Create an empty attendance file for the given lecture."""
    with open(attendance_file_name(lecture_name), "x"):
        pass


def read_existing_attendance(lecture_name: str) -> str:
    with open(attendance_file_name(lecture_name), "r") as attendance_file:
        return attendance_file.read()


def take_attendance(lecture_name: str, usc_id: str, time_str: str) -> None:
    """Append a student's attendance record when the student has not already checked in."""
    file_name = attendance_file_name(lecture_name)
    current_records = read_existing_attendance(lecture_name)
    attendance_record = f"{usc_id} {time_str}"

    if usc_id not in current_records:
        with open(file_name, "a") as attendance_file:
            attendance_file.write(attendance_record + "\n")


def convert_time_to_minutes(time_str: str) -> int:
    hours, minutes = time_str.split(":")
    return int(hours) * 60 + int(minutes)


def late_attendance(lecture_name: str, start_time: str) -> List[bool]:
    """Return whether each recorded student arrived at least 20 minutes late."""
    class_start_minutes = convert_time_to_minutes(start_time)
    late_flags = []

    with open(attendance_file_name(lecture_name), "r") as attendance_file:
        for record in attendance_file:
            arrival_time = record.strip().split()[-1]
            arrival_minutes = convert_time_to_minutes(arrival_time)
            late_flags.append(arrival_minutes - class_start_minutes >= 20)

    return late_flags
