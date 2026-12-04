
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from datetime import datetime
from pathlib import Path

import main as certificate_main

from config import (
    EXCEL_FILE,
    TEMPLATE_FILE,
    OUTPUT_DIR
)


# ==========================================
# FILE BROWSING
# ==========================================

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


# ==========================================
# PROGRESS UPDATE
# ==========================================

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


# ==========================================
# GENERATE CERTIFICATES
# ==========================================

def generate_certificates():

    excel_file = excel_entry.get().strip()
    template_file = template_entry.get().strip()
    issued_date_text = issued_date_entry.get().strip()

    if not excel_file or not Path(excel_file).is_file():
        messagebox.showerror(
            "Missing Excel File",
            "Please select a valid Excel file."
        )
        return

    if not template_file or not Path(template_file).is_file():
        messagebox.showerror(
            "Missing Word Template",
            "Please select a valid Word template."
        )
        return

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
        return

    generate_button.config(state="disabled")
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

        status_label.config(text="Generation completed!")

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

        status_label.config(text="Generation failed.")

        messagebox.showerror(
            "Error",
            str(error)
        )

    finally:
        generate_button.config(state="normal")


# ==========================================
# OPEN OUTPUT FOLDER
# ==========================================

def open_output_folder():

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    import os
    os.startfile(OUTPUT_DIR)


# ==========================================
# MAIN GUI WINDOW
# ==========================================

root = tk.Tk()

root.title("Bulk Certificate Generator")
root.geometry("780x570")
root.resizable(False, False)

style = ttk.Style()

style.configure(
    "Title.TLabel",
    font=("Arial", 20, "bold")
)

style.configure(
    "Heading.TLabel",
    font=("Arial", 11, "bold")
)

# Heading
heading = ttk.Label(
    root,
    text="BULK CERTIFICATE GENERATOR",
    style="Title.TLabel"
)

heading.pack(pady=25)

# Main frame
main_frame = ttk.Frame(
    root,
    padding=25
)

main_frame.pack(fill="both", expand=True)

# Excel file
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

# Word template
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

# Issued date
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

# Generate button
generate_button = ttk.Button(
    main_frame,
    text="Generate Certificates",
    command=generate_certificates
)

generate_button.grid(
    row=3,
    column=0,
    columnspan=3,
    pady=30
)

# Progress bar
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

# Status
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

# Open output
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

# Footer
ttk.Label(
    root,
    text="Digol Technologies | Bulk Certificate Generator",
    font=("Arial", 9)
).pack(pady=10)


if __name__ == "__main__":
    root.mainloop()
