
from pathlib import Path

# Main project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Input
INPUT_DIR = BASE_DIR / "input"
EXCEL_FILE = INPUT_DIR / "sample_data.xlsx"

# Word template
TEMPLATE_DIR = BASE_DIR / "templates"
TEMPLATE_FILE = TEMPLATE_DIR / "template1.docx"

# Output
OUTPUT_DIR = BASE_DIR / "output"
CERTIFICATE_DIR = OUTPUT_DIR / "certificates"
PREVIEW_DIR = OUTPUT_DIR / "preview"
REPORT_DIR = OUTPUT_DIR / "reports"

# Date format
DATE_FORMAT = "%d/%m/%Y"

# Create folders automatically
for folder in [
    CERTIFICATE_DIR,
    PREVIEW_DIR,
    REPORT_DIR
]:
    folder.mkdir(parents=True, exist_ok=True)
