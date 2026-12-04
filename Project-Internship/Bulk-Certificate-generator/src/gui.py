
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from datetime import datetime
from pathlib import Path
import os

import pandas as pd
import processor
import main as certificate_main

from config import (
    EXCEL_FILE,
    TEMPLATE_FILE,
    OUTPUT_DIR
)


def browse_excel():

    file_path = filedialog.askopenfilename(
        title="Select Excel File",
        filetypes=[
            ("Excel Files", "*.xlsx")
        ]
    )

    if file_path:
        excel_entry.delete(0, tk.END)
        excel_entry.insert(0, file_path)


def browse_template():

    file_path = filedialog.askopenfilename(
        title="Select Word Template",
        filetypes=[
            ("Word Documents", "*.docx")
        ]
    )

    if file_path:
        template_entry.delete(0, tk.END)
        template_entry.insert(0, file_path)


def get_selected_files_and_date():

    excel_file = excel_entry.get().strip()
    template_file = template_entry.get().strip()
    issued_date_text = issued_date_entry.get().strip()

    if not excel_file or not Path(excel_file).is_file():
        messagebox.showerror(
            "Missing Excel File",
            "Please select a valid Excel file."
        )
        return None

    if not template_file or not Path(template_file).is_file():
        messagebox.showerror(
            "Missing Word Template",
            "Please select a valid Word template."
        )
        return None

    try:
        issued_date = datetime.strptime(
            issued_date_text,
            "%d/%m/%Y"
        )

    except ValueError:
        messagebox.showerror(
            "Invalid Date",
            "Enter issued date in DD/MM/YYYY format."
        )
        return None

    return excel_file, template_file, issued_date


def preview_certificate():

    selected = get_selected_files_and_date()

    if selected is None:
        return

    excel_file, template_file, issued_date = selected

    preview_button.config(state="disabled")
    status_label.config(text="Preparing certificate preview...")
    root.update_idletasks()

    try:

        # Use the selected Word template
        processor.TEMPLATE_FILE = Path(template_file)

        # Read Excel data
        data = pd.read_excel(excel_file)

        required_columns = [
            "Student_Name",
            "Father_Name",
            "Grade",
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
            raise ValueError(
                "Excel file contains no student records."
            )

        # Find the first valid student
        valid_student = None
        invalid_count = 0

        for index, row in data.iterrows():

            student_data = row.to_dict()

            errors = processor.validate_student_data(
                student_data
            )

            if not errors:
                valid_student = student_data
                break

            invalid_count += 1

        if valid_student is None:
            raise ValueError(
                "No valid student record was found.\n"
                "Please check the student names, grades "
                "and internship dates in Excel."
            )

        # Generate preview DOCX
        preview_path = processor.generate_preview(
            valid_student,
            issued_date
        )

        # Open preview in Microsoft Word
        os.startfile(str(preview_path))

        status_label.config(
            text="Certificate preview opened successfully."
        )

        messagebox.showinfo(
            "Preview Ready",
            f"Preview created successfully!\n\n"
            f"Student: {valid_student['Student_Name']}\n\n"
            f"Preview saved at:\n{preview_path}\n\n"
            f"Check the certificate before generating "
            f"the full batch."
        )

    except Exception as error:

        status_label.config(
            text="Preview generation failed."
        )

        messagebox.showerror(
            "Preview Error",
            str(error)
        )

    finally:
        preview_button.config(state="normal")


def update_progress(current, total):

    percentage = (current / total) * 100

    progress_bar["value"] = percentage

    progress_label.config(
        text=f"Processing: {current}/{total}"
    )

    root.update_idletasks()


def update_status(message):

    status_label.config(text=message)

    root.update_idletasks()


def generate_certificates():

    selected = get_selected_files_and_date()

    if selected is None:
        return

    excel_file, template_file, issued_date = selected

    generate_button.config(state="disabled")
    preview_button.config(state="disabled")

    progress_bar["value"] = 0
    progress_label.config(text="Starting...")
    status_label.config(text="Generating certificates...")

    try:

        result = certificate_main.main(
            excel_file=excel_file,
            template_file=template_file,
            issued_date=issued_date,
            progress_callback=update_progress,
            status_callback=update_status
        )

        progress_bar["value"] = 100

        status_label.config(
            text="Generation completed!"
        )

        messagebox.showinfo(
            "Generation Complete",
            f"Total Records: {result['total']}\n"
            f"Generated/Regenerated: {result['generated']}\n"
            f"Updated: {result['updated']}\n"
            f"Skipped: {result['skipped']}\n"
            f"Failed: {result['failed']}\n\n"
            f"Report saved at:\n{result['report']}"
        )

    except Exception as error:

        status_label.config(
            text="Generation failed."
        )

        messagebox.showerror(
            "Error",
            str(error)
        )

    finally:
        generate_button.config(state="normal")
        preview_button.config(state="normal")


def open_output_folder():

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    os.startfile(str(OUTPUT_DIR))


# -----------------------------
# MAIN GUI WINDOW
# -----------------------------

root = tk.Tk()

root.title("Bulk Certificate Generator")
root.geometry("780x600")
root.resizable(False, False)


# -----------------------------
# GUI STYLES
# -----------------------------

style = ttk.Style()

style.theme_use("clam")

style.configure(
    "Title.TLabel",
    font=("Arial", 20, "bold")
)

style.configure(
    "Heading.TLabel",
    font=("Arial", 11, "bold")
)

# Green preview button
style.configure(
    "Preview.TButton",
    background="#198754",
    foreground="white",
    font=("Arial", 10, "bold"),
    padding=8
)

style.map(
    "Preview.TButton",
    background=[
        ("active", "#146c43"),
        ("disabled", "#A5A5A5")
    ],
    foreground=[
        ("disabled", "#EEEEEE")
    ]
)


# -----------------------------
# HEADING
# -----------------------------

heading = ttk.Label(
    root,
    text="BULK CERTIFICATE GENERATOR",
    style="Title.TLabel"
)

heading.pack(pady=25)


main_frame = ttk.Frame(
    root,
    padding=25
)

main_frame.pack(fill="both", expand=True)


# -----------------------------
# EXCEL FILE SELECTION
# -----------------------------

ttk.Label(
    main_frame,
    text="Select Excel File:",
    style="Heading.TLabel"
).grid(row=0, column=0, sticky="w", pady=15)

excel_entry = ttk.Entry(
    main_frame,
    width=55
)

excel_entry.grid(
    row=0,
    column=1,
    padx=10
)

ttk.Button(
    main_frame,
    text="Browse",
    command=browse_excel
).grid(row=0, column=2)

excel_entry.insert(0, str(EXCEL_FILE))


# -----------------------------
# WORD TEMPLATE SELECTION
# -----------------------------

ttk.Label(
    main_frame,
    text="Select Word Template:",
    style="Heading.TLabel"
).grid(row=1, column=0, sticky="w", pady=15)

template_entry = ttk.Entry(
    main_frame,
    width=55
)

template_entry.grid(
    row=1,
    column=1,
    padx=10
)

ttk.Button(
    main_frame,
    text="Browse",
    command=browse_template
).grid(row=1, column=2)

template_entry.insert(0, str(TEMPLATE_FILE))


# -----------------------------
# ISSUED DATE
# -----------------------------

ttk.Label(
    main_frame,
    text="Issued Date (DD/MM/YYYY):",
    style="Heading.TLabel"
).grid(row=2, column=0, sticky="w", pady=15)

issued_date_entry = ttk.Entry(
    main_frame,
    width=25
)

issued_date_entry.grid(
    row=2,
    column=1,
    sticky="w",
    padx=10
)

issued_date_entry.insert(
    0,
    datetime.today().strftime("%d/%m/%Y")
)


# -----------------------------
# PREVIEW BUTTON (GREEN)
# -----------------------------

preview_button = ttk.Button(
    main_frame,
    text="Preview Certificate",
    style="Preview.TButton",
    command=preview_certificate
)

preview_button.grid(
    row=3,
    column=0,
    pady=25,
    padx=10
)


# -----------------------------
# GENERATE BUTTON
# -----------------------------

generate_button = ttk.Button(
    main_frame,
    text="Generate Certificates",
    style="Preview.TButton",
    command=generate_certificates
    )

generate_button.grid(
    row=3,
    column=1,
    columnspan=2,
    pady=25
)


# -----------------------------
# PROGRESS BAR
# -----------------------------

progress_bar = ttk.Progressbar(
    main_frame,
    length=500,
    mode="determinate",
    maximum=100
)

progress_bar.grid(
    row=4,
    column=0,
    columnspan=3,
    pady=10
)


progress_label = ttk.Label(
    main_frame,
    text="Waiting to start..."
)

progress_label.grid(
    row=5,
    column=0,
    columnspan=3
)


# -----------------------------
# STATUS LABEL
# -----------------------------

status_label = ttk.Label(
    main_frame,
    text="Ready",
    font=("Arial", 10)
)

status_label.grid(
    row=6,
    column=0,
    columnspan=3,
    pady=15
)


# -----------------------------
# OPEN OUTPUT FOLDER
# -----------------------------

ttk.Button(
    main_frame,
    text="Open Output Folder",
    command=open_output_folder
).grid(
    row=7,
    column=0,
    columnspan=3,
    pady=10
)


# -----------------------------
# FOOTER
# -----------------------------

ttk.Label(
    root,
    text="Digol Technologies | Bulk Certificate Generator",
    font=("Arial", 9)
).pack(pady=10)


if __name__ == "__main__":
    root.mainloop()
