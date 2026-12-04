
import sys
from pathlib import Path

sys.path.insert(
    0,
    str(Path(__file__).resolve().parent.parent / "src")
)

from processor import validate_student_data


def test_valid_student_data():
    student = {
        "Student_Name": "Aarav Patel",
        "Father_Name": "Rajesh Patel",
        "Grade": "A",
        "Starting_Date": "12 Nov 2026",
        "Ending_Date": "05 Dec 2026"
    }

    assert validate_student_data(student) == []


def test_missing_grade():
    student = {
        "Student_Name": "Aarav Patel",
        "Father_Name": "Rajesh Patel",
        "Grade": "",
        "Starting_Date": "12 Nov 2026",
        "Ending_Date": "05 Dec 2026"
    }

    errors = validate_student_data(student)

    assert any("Grade is missing" in error for error in errors)


def test_invalid_date():
    student = {
        "Student_Name": "Aarav Patel",
        "Father_Name": "Rajesh Patel",
        "Grade": "A",
        "Starting_Date": "invalid",
        "Ending_Date": "05 Dec 2026"
    }

    errors = validate_student_data(student)

    assert len(errors) > 0
