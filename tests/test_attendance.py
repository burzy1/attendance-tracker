"""Tests for the attendance tracker module."""

import json

import pytest

from attendance import (
    AttendanceRecord,
    attendance_percentage,
    can_sit_exam,
    save_records_json,
)


def test_attendance_percentage_normal_case() -> None:
    record = AttendanceRecord(student_id="S1", held=20, attended=15)
    assert attendance_percentage(record) == 75.0


def test_attendance_percentage_boundary_zero_attended() -> None:
    record = AttendanceRecord(student_id="S1", held=10, attended=0)
    assert attendance_percentage(record) == 0.0


def test_attendance_percentage_boundary_full_attendance() -> None:
    record = AttendanceRecord(student_id="S1", held=10, attended=10)
    assert attendance_percentage(record) == 100.0


@pytest.mark.parametrize(
    ("held", "attended", "expected"),
    [
        (4, 2, False),  # 50% -> below 75%
        (4, 3, True),   # 75% -> exact boundary
        (100, 74, False),
        (100, 75, True),
        (100, 76, True),
    ],
)
def test_can_sit_exam_parametrized(held: int, attended: int, expected: bool) -> None:
    record = AttendanceRecord(student_id="S1", held=held, attended=attended)
    assert can_sit_exam(record) is expected


def test_invalid_zero_classes_held_raises_value_error() -> None:
    record = AttendanceRecord(student_id="S1", held=0, attended=0)
    with pytest.raises(ValueError, match="held"):
        attendance_percentage(record)


def test_invalid_negative_held_raises_value_error() -> None:
    record = AttendanceRecord(student_id="S1", held=-5, attended=0)
    with pytest.raises(ValueError, match="held"):
        attendance_percentage(record)


def test_invalid_negative_attended_raises_value_error() -> None:
    record = AttendanceRecord(student_id="S1", held=10, attended=-1)
    with pytest.raises(ValueError, match="attended"):
        attendance_percentage(record)


def test_invalid_attended_exceeds_held_raises_value_error() -> None:
    record = AttendanceRecord(student_id="S1", held=5, attended=6)
    with pytest.raises(ValueError, match="attended"):
        attendance_percentage(record)


def test_invalid_empty_student_id_raises_value_error() -> None:
    record = AttendanceRecord(student_id="   ", held=5, attended=3)
    with pytest.raises(ValueError, match="student_id"):
        attendance_percentage(record)

def test_save_records_json_uses_injected_writer() -> None:
    written: list[str] = []

    def fake_writer(text: str) -> None:
        written.append(text)

    records = [
        AttendanceRecord(student_id="S1", held=10, attended=8),
        AttendanceRecord(student_id="S2", held=10, attended=7),
    ]
    save_records_json(records, fake_writer)

    assert len(written) == 1
    data = json.loads(written[0])
    assert data[0]["student_id"] == "S1"
    assert data[0]["percentage"] == 80.0
    assert data[0]["can_sit_exam"] is True
    assert data[1]["student_id"] == "S2"
    assert data[1]["can_sit_exam"] is False