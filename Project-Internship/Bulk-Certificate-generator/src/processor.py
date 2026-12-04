
from pathlib import Path
from datetime import datetime, date
import re

from docx import Document

from config import (
    TEMPLATE_FILE,
    CERTIFICATE_DIR,
    PREVIEW_DIR,
    DATE_FORMAT
)


# ==========================================
# DATE FORMATTING
# ==========================================

def format_date(value):
    """Convert dates into DD/MM/YYYY format."""

    if isinstance(value, (datetime, date)):
        return value.strftime(DATE_FORMAT)

    if isinstance(value, str):
        for fmt in (
            "%d/%m/%Y",
            "%d-%m-%Y",
            "%Y-%m-%d",
            "%d %B %Y",
            "%d %b %Y"
        ):
            try:
                return datetime.strptime(
                    value.strip(), fmt
                ).strftime(DATE_FORMAT)

            except ValueError:
                continue

    raise ValueError(f"Invalid date: {value}")


# ==========================================
# STUDENT DATA VALIDATION
# ==========================================

def validate_student_data(student_data):
    """Validate student information and internship dates."""

    required_fields = [
        "Student_Name",
        "Father_Name",
        "Grade",
        "Starting_Date",
        "Ending_Date"
    ]

    errors = []

    # Check missing information
    for field in required_fields:
        value = student_data.get(field)

        if value is None or str(value).strip().lower() in (
            "", "nan", "nat", "none"
        ):
            errors.append(f"{field} is missing.")

    # Stop if either date is missing
    if (
        student_data.get("Starting_Date") is None
        or student_data.get("Ending_Date") is None
        or str(student_data.get("Starting_Date")).strip().lower()
        in ("", "nan", "nat", "none")
        or str(student_data.get("Ending_Date")).strip().lower()
        in ("", "nan", "nat", "none")
    ):
        return errors

    # Validate date formats and date order
    try:
        starting_date = datetime.strptime(
            format_date(student_data["Starting_Date"]),
            DATE_FORMAT
        ).date()

        ending_date = datetime.strptime(
            format_date(student_data["Ending_Date"]),
            DATE_FORMAT
        ).date()

    except (ValueError, TypeError):
        errors.append(
            "Starting_Date or Ending_Date has an invalid date."
        )
        return errors

    if starting_date > ending_date:
        errors.append(
            "Starting date cannot be later than ending date."
        )

    return errors


# ==========================================
# WORD PLACEHOLDER REPLACEMENT
# ==========================================

def replace_in_paragraph(paragraph, replacements):
    """Replace placeholders even if Word splits them across runs."""

    for placeholder, replacement in replacements.items():

        full_text = "".join(
            run.text for run in paragraph.runs
        )

        positions = []
        start = 0

        while True:
            index = full_text.find(placeholder, start)

            if index == -1:
                break

            positions.append(index)
            start = index + len(placeholder)

        for position in reversed(positions):

            start_pos = position
            end_pos = position + len(placeholder)

            runs = paragraph.runs

            current_position = 0
            start_run = None
            end_run = None

            start_offset = 0
            end_offset = 0

            for i, run in enumerate(runs):

                run_end = current_position + len(run.text)

                if (
                    start_run is None
                    and current_position <= start_pos < run_end
                ):
                    start_run = i
                    start_offset = start_pos - current_position

                if current_position < end_pos <= run_end:
                    end_run = i
                    end_offset = end_pos - current_position

                current_position = run_end

            if start_run is None or end_run is None:
                continue

            if start_run == end_run:

                run = runs[start_run]

                run.text = (
                    run.text[:start_offset]
                    + str(replacement)
                    + run.text[end_offset:]
                )

            else:

                first_run = runs[start_run]
                last_run = runs[end_run]

                first_run.text = (
                    first_run.text[:start_offset]
                    + str(replacement)
                )

                last_run.text = last_run.text[end_offset:]

                for i in range(start_run + 1, end_run):
                    runs[i].text = ""


# ==========================================
# PROCESS WORD DOCUMENT CONTENT
# ==========================================

def process_container(container, replacements):

    for paragraph in container.paragraphs:
        replace_in_paragraph(paragraph, replacements)

    for table in container.tables:

        for row in table.rows:

            for cell in row.cells:
                process_container(cell, replacements)


def replace_document_placeholders(document, replacements):

    process_container(document, replacements)

    for section in document.sections:

        process_container(section.header, replacements)
        process_container(section.footer, replacements)

        process_container(
            section.first_page_header, replacements
        )

        process_container(
            section.first_page_footer, replacements
        )

        process_container(
            section.even_page_header, replacements
        )

        process_container(
            section.even_page_footer, replacements
        )


# ==========================================
# PREPARE CERTIFICATE DATA
# ==========================================

def prepare_replacements(student_data, issued_date):

    replacements = {
        "{{ISSUED_DATE}}": format_date(issued_date),

        "{{STUDENT_NAME}}": str(
            student_data["Student_Name"]
        ).strip(),

        "{{FATHER_NAME}}": str(
            student_data["Father_Name"]
        ).strip(),

        "{{GRADE}}": str(
            student_data["Grade"]
        ).strip(),

        "{{STARTING_DATE}}": format_date(
            student_data["Starting_Date"]
        ),

        "{{ENDING_DATE}}": format_date(
            student_data["Ending_Date"]
        )
    }

    for placeholder, value in replacements.items():

        if not value or value.lower() == "nan":
            raise ValueError(
                f"Missing information for {placeholder}"
            )

    return replacements


# ==========================================
# UNIQUE CERTIFICATE FILENAMES
# ==========================================

def get_unique_filename(folder, student_name):

    safe_name = re.sub(
        r'[<>:"/\\|?*]',
        "_",
        str(student_name).strip()
    )

    safe_name = safe_name or "Student"

    filename = f"{safe_name}_Certificate.docx"

    output_path = folder / filename

    counter = 2

    while output_path.exists():

        filename = (
            f"{safe_name}_Certificate_{counter}.docx"
        )

        output_path = folder / filename
        counter += 1

    return output_path


# ==========================================
# GENERATE CERTIFICATE
# ==========================================

def generate_certificate(student_data, issued_date):

    if not TEMPLATE_FILE.exists():
        raise FileNotFoundError(
            f"Word template not found: {TEMPLATE_FILE}"
        )

    errors = validate_student_data(student_data)

    if errors:
        raise ValueError("; ".join(errors))

    replacements = prepare_replacements(
        student_data, issued_date
    )

    document = Document(TEMPLATE_FILE)

    replace_document_placeholders(
        document, replacements
    )

    output_path = get_unique_filename(
        CERTIFICATE_DIR,
        student_data["Student_Name"]
    )

    document.save(output_path)

    return output_path


# ==========================================
# GENERATE PREVIEW
# ==========================================

def generate_preview(student_data, issued_date):

    if not TEMPLATE_FILE.exists():
        raise FileNotFoundError(
            f"Word template not found: {TEMPLATE_FILE}"
        )

    errors = validate_student_data(student_data)

    if errors:
        raise ValueError("; ".join(errors))

    replacements = prepare_replacements(
        student_data, issued_date
    )

    document = Document(TEMPLATE_FILE)

    replace_document_placeholders(
        document, replacements
    )

    preview_path = (
        PREVIEW_DIR / "certificate_preview.docx"
    )

    document.save(preview_path)

    return preview_path
