"""Core attendance tracking module."""

from dataclasses import dataclass


@dataclass(frozen=True)
class AttendanceRecord:
    """Represents a student's attendance counts."""

    student_id: str
    held: int
    attended: int


def validate_record(record: AttendanceRecord) -> None:
    """Validate attendance record fields and raise ValueError on invalid input."""
    if not record.student_id.strip():
        raise ValueError("student_id must not be empty.")
    if record.held <= 0:
        raise ValueError("held classes must be greater than 0.")
    if record.attended < 0:
        raise ValueError("attended classes cannot be negative.")
    if record.attended > record.held:
        raise ValueError("attended classes cannot exceed held classes.")


def attendance_percentage(record: AttendanceRecord) -> float:
    """Calculate a student's attendance percentage."""
    validate_record(record)
    return (record.attended / record.held) * 100.0


def can_sit_exam(record: AttendanceRecord) -> bool:
    """Return True if the student meets the minimum 75% attendance requirement."""
    return attendance_percentage(record) >= 75.0