
import json
import hashlib

from config import REPORT_DIR


HISTORY_FILE = REPORT_DIR / "generation_history.json"


def load_history():

    if not HISTORY_FILE.exists():
        return {}

    try:
        with open(
            HISTORY_FILE,
            "r",
            encoding="utf-8"
        ) as file:
            return json.load(file)

    except (json.JSONDecodeError, OSError):
        return {}


def save_history(history):

    REPORT_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(
        HISTORY_FILE,
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(
            history,
            file,
            indent=4
        )


def create_student_key(student_data):

    name = str(
        student_data["Student_Name"]
    ).strip().lower()

    father = str(
        student_data["Father_Name"]
    ).strip().lower()

    return f"{name}|{father}"


def create_record_signature(student_data):

    fields = [
        "ID_Number",
        "Student_Name",
        "Father_Name",
        "Grade",
        "Starting_Date",
        "Ending_Date"
    ]

    record = {}

    for field in fields:

        value = student_data[field]

        if value is None or str(value).lower() in (
            "nan", "nat", "none", "<na>"
        ):
            record[field] = ""

        elif hasattr(value, "isoformat"):
            record[field] = value.isoformat()

        else:
            record[field] = str(value).strip()

    record_text = json.dumps(
        record,
        sort_keys=True
    )

    return hashlib.sha256(
        record_text.encode("utf-8")
    ).hexdigest()
