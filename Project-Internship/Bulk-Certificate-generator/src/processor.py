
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


def is_missing(value):
    """Check whether a value is empty or missing."""

    if value is None:
        return True

    try:
        if str(value).strip().lower() in (
            "", "nan", "nat", "none", "<na>"
        ):
            return True
    except Exception:
        return True

    return False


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


def validate_student_data(student_data):
    """Validate mandatory student details and internship dates."""

    # Grade is intentionally NOT mandatory.
    required_fields = [
        "ID_Number",
        "Student_Name",
        "Father_Name",
        "Starting_Date",
        "Ending_Date"
    ]

    errors = []

    for field in required_fields:
        if is_missing(student_data.get(field)):
            errors.append(f"{field} is missing.")

    # Do not validate dates if one is missing.
    if (
        is_missing(student_data.get("Starting_Date"))
        or is_missing(student_data.get("Ending_Date"))
    ):
        return errors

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


def replace_in_paragraph(paragraph, replacements):
    """Replace placeholders even when Word splits them across runs."""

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


def prepare_replacements(student_data, issued_date):
    """Prepare all Word template placeholder values."""

    # Grade is optional.
    grade = student_data.get("Grade", "")

    if is_missing(grade):
        grade = "  "
    else:
        grade = str(grade).strip()

    replacements = {
        "{{ID_NO}}": str(
            student_data["ID_Number"]
        ).strip(),

        "{{ISSUED_DATE}}": format_date(issued_date),

        "{{STUDENT_NAME}}": str(
            student_data["Student_Name"]
        ).strip(),

        "{{FATHER_NAME}}": str(
            student_data["Father_Name"]
        ).strip(),

        "{{GRADE}}": grade,

        "{{STARTING_DATE}}": format_date(
            student_data["Starting_Date"]
        ),

        "{{ENDING_DATE}}": format_date(
            student_data["Ending_Date"]
        )
    }

    # Check mandatory replacement values.
    # Do not check GRADE because it is optional.
    for placeholder, value in replacements.items():

        if placeholder == "{{GRADE}}":
            continue

        if not value:
            raise ValueError(
                f"Missing information for {placeholder}"
            )

    return replacements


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

    CERTIFICATE_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    output_path = get_unique_filename(
        CERTIFICATE_DIR,
        student_data["Student_Name"]
    )

    document.save(output_path)

    return output_path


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

    PREVIEW_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    preview_path = (
        PREVIEW_DIR / "certificate_preview.docx"
    )

    document.save(preview_path)

    return preview_path
