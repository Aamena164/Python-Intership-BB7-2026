
import csv
from pathlib import Path
from datetime import datetime

import pandas as pd

from config import (
    EXCEL_FILE,
    CERTIFICATE_DIR,
    REPORT_DIR
)

import processor

from history_manager import (
    load_history,
    save_history,
    create_student_key,
    create_record_signature
)


def main(
    excel_file=None,
    template_file=None,
    issued_date=None,
    progress_callback=None,
    status_callback=None
):
    if excel_file is None:
        excel_file = EXCEL_FILE

    if template_file is not None:
        processor.TEMPLATE_FILE = Path(template_file)

    if issued_date is None:
        issued_date = datetime.today()

    excel_file = Path(excel_file)

    if not excel_file.exists():
        raise FileNotFoundError("Excel file not found.")

    if not processor.TEMPLATE_FILE.exists():
        raise FileNotFoundError("Word template not found.")

    # Preserve ID numbers as text, including letters and leading zeros.
    data = pd.read_excel(
        excel_file,
        dtype={"ID_Number": "string"}
    )

    # Grade is optional because it can be written manually later.
    required_columns = [
        "ID_Number",
        "Student_Name",
        "Father_Name",
        "Starting_Date",
        "Ending_Date"
    ]

    missing_columns = [
        column for column in required_columns
        if column not in data.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing Excel columns: {missing_columns}"
        )

    if data.empty:
        raise ValueError("Excel file contains no records.")

    history = load_history()

    success_count = 0
    updated_count = 0
    skipped_count = 0
    failed_count = 0

    report_records = []
    total_records = len(data)

    for index, row in data.iterrows():

        student_data = row.to_dict()

        student_name = str(
            student_data.get("Student_Name", "")
        )

        status = "FAILED"
        filename = ""
        error_message = ""

        try:
            validation_errors = (
                processor.validate_student_data(student_data)
            )

            if validation_errors:
                raise ValueError(
                    "; ".join(validation_errors)
                )

            student_key = create_student_key(student_data)
            signature = create_record_signature(student_data)

            previous_record = history.get(student_key)

            if previous_record:

                old_filename = previous_record.get(
                    "filename", ""
                )

                old_file = CERTIFICATE_DIR / old_filename

                if (
                    previous_record.get("signature") == signature
                    and old_filename
                    and old_file.exists()
                ):
                    status = "SKIPPED"
                    filename = old_filename
                    skipped_count += 1

                else:
                    if previous_record.get("signature") == signature:
                        status = "REGENERATED"
                    else:
                        status = "UPDATED"

                    certificate_path = processor.generate_certificate(
                        student_data,
                        issued_date
                    )

                    filename = certificate_path.name

                    history[student_key] = {
                        "signature": signature,
                        "filename": filename
                    }

                    save_history(history)

                    if status == "UPDATED":
                        updated_count += 1
                    else:
                        success_count += 1

            else:
                status = "GENERATED"

                certificate_path = processor.generate_certificate(
                    student_data,
                    issued_date
                )

                filename = certificate_path.name

                history[student_key] = {
                    "signature": signature,
                    "filename": filename
                }

                save_history(history)

                success_count += 1

        except Exception as error:
            status = "FAILED"
            error_message = str(error)
            failed_count += 1

        report_records.append({
            "ID Number": str(
                student_data.get("ID_Number", "")
            ),
            "Student Name": student_name,
            "Status": status,
            "Certificate File": filename,
            "Error": error_message
        })

        if status_callback:
            status_callback(
                f"{status}: {student_name}"
            )

        if progress_callback:
            progress_callback(index + 1, total_records)

    REPORT_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    timestamp = datetime.now().strftime(
        "%Y%m%d_%H%M%S"
    )

    report_file = REPORT_DIR / (
        f"generation_report_{timestamp}.csv"
    )

    with open(
        report_file,
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "ID Number",
                "Student Name",
                "Status",
                "Certificate File",
                "Error"
            ]
        )

        writer.writeheader()
        writer.writerows(report_records)

    return {
        "total": total_records,
        "generated": success_count,
        "updated": updated_count,
        "skipped": skipped_count,
        "failed": failed_count,
        "report": str(report_file)
    }


if __name__ == "__main__":
    result = main()
    print(result)
