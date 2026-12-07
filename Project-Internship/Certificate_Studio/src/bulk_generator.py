
from pathlib import Path
import re

from .certificate import create_certificate


def generate_bulk_certificates(
    participants,
    template_path,
    batch_name
):

    # Find the main project folder
    project_folder = Path(__file__).resolve().parent.parent

    # Clean batch name for folder creation
    safe_batch_name = re.sub(
        r'[\\/:*?"<>|]',
        "",
        batch_name
    ).strip()

    if not safe_batch_name:
        safe_batch_name = "Bulk_Batch"

    # Create a separate output folder for this batch
    output_folder = (
        project_folder / "output" / safe_batch_name
    )

    output_folder.mkdir(
        parents=True,
        exist_ok=True
    )

    generated_files = []

    # Generate certificate for each student
    for student in participants:

        name = student["Name"]
        course = student["Course"]
        date = student["Date"]

        output_path = create_certificate(
            template_path,
            name,
            course,
            date,
            output_folder
        )

        generated_files.append(output_path)

    return generated_files
