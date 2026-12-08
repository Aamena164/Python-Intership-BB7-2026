
import sys
from pathlib import Path
from datetime import datetime

from docx import Document

sys.path.insert(
    0,
    str(Path(__file__).resolve().parent.parent / "src")
)

import processor


def test_certificate_generation(tmp_path, monkeypatch):

    # Create a temporary Word template
    template_path = tmp_path / "template.docx"

    document = Document()

    document.add_paragraph(
        "{{ID_NO}}"
    )


    document.add_paragraph(
        "{{ISSUED_DATE}}"
    )

    document.add_paragraph(
        "{{STUDENT_NAME}}"
    )

    document.add_paragraph(
        "{{FATHER_NAME}}"
    )

    document.add_paragraph(
        "{{GRADE}}"
    )

    document.add_paragraph(
        "{{STARTING_DATE}}"
    )

    document.add_paragraph(
        "{{ENDING_DATE}}"
    )

    document.save(template_path)

    # Use temporary folders for testing
    output_folder = tmp_path / "certificates"
    output_folder.mkdir()

    monkeypatch.setattr(
        processor,
        "TEMPLATE_FILE",
        template_path
    )

    monkeypatch.setattr(
        processor,
        "CERTIFICATE_DIR",
        output_folder
    )

    student = {
    "ID_Number": "BCA2026001",
    "Student_Name": "Aarav Patel",
    "Father_Name": "Rajesh Patel",
    "Grade": "",
    "Starting_Date": "12 Nov 2026",
    "Ending_Date": "05 Dec 2026"
    }
    

    result = processor.generate_certificate(
        student,
        datetime(2026, 12, 4)
    )

    assert result.exists()

    generated_doc = Document(result)

    text = "\n".join(
        paragraph.text
        for paragraph in generated_doc.paragraphs
    )

    assert "Aarav Patel" in text
    assert "{{STUDENT_NAME}}" not in text
