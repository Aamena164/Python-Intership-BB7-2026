
import sys
from pathlib import Path

sys.path.insert(
    0,
    str(Path(__file__).resolve().parent.parent / "src")
)

from processor import validate_student_data


def sample_student():

    return {
        "ID_Number": "DIG-2026-001",
        "Student_Name": "Aarav Patel",
        "Father_Name": "Rajesh Patel",
        "Grade": "BCA",
        "Starting_Date": "12 Nov 2026",
        "Ending_Date": "05 Dec 2026"
    }


def test_valid_student_data():

    student = sample_student()

    assert validate_student_data(student) == []


def test_missing_id_number():

    student = sample_student()
    student["ID_Number"] = ""

    errors = validate_student_data(student)

    assert any(
        "ID_Number is missing" in error
        for error in errors
    )


def test_missing_grade():
    student = {
        "ID_Number": "123456",
        "Student_Name": "Aarav Patel",
        "Father_Name": "Rajesh Patel",
        "Grade": "",
        "Starting_Date": "12 Nov 2026",
        "Ending_Date": "05 Dec 2026"
    }

    errors = validate_student_data(student)

    assert not any("Grade is missing" in error for error in errors)
    assert errors == []


def test_invalid_date():

    student = sample_student()
    student["Starting_Date"] = "invalid"

    errors = validate_student_data(student)

    assert len(errors) > 0


def test_id_number_with_characters():

    student = sample_student()
    student["ID_Number"] = "BCA/26/001"

    assert validate_student_data(student) == []
