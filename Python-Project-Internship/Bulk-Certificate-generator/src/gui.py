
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
    CERTIFICATE_DIR
)


# ==========================================
# APPLICATION SETTINGS
# ==========================================

root = tk.Tk()
root.title("Bulk Certificate Generator")
root.geometry("850x650")
root.resizable(False, False)
root.configure(bg="#F3F6FB")

BLUE = "#173B67"
LIGHT_BLUE = "#EAF1FA"
GREEN = "#198754"
DARK = "#26364A"
GREY = "#68778A"
WHITE = "#FFFFFF"
BG = "#F3F6FB"

selected_template = tk.StringVar(value=str(TEMPLATE_FILE))
selected_excel = tk.StringVar(value=str(EXCEL_FILE))
issued_date = tk.StringVar(
    value=datetime.today().strftime("%d/%m/%Y")
)
output_folder = tk.StringVar(value=str(CERTIFICATE_DIR))


# ==========================================
# STYLES
# ==========================================

style = ttk.Style()
style.theme_use("clam")

style.configure(
    "TFrame",
    background=BG
)

style.configure(
    "Card.TFrame",
    background=WHITE
)

style.configure(
    "Title.TLabel",
    background=BLUE,
    foreground=WHITE,
    font=("Segoe UI", 20, "bold")
)

style.configure(
    "Subtitle.TLabel",
    background=BLUE,
    foreground="#DCE8F5",
    font=("Segoe UI", 10)
)

style.configure(
    "Heading.TLabel",
    background=WHITE,
    foreground=DARK,
    font=("Segoe UI", 15, "bold")
)

style.configure(
    "Description.TLabel",
    background=WHITE,
    foreground=GREY,
    font=("Segoe UI", 10)
)

style.configure(
    "Field.TLabel",
    background=WHITE,
    foreground=DARK,
    font=("Segoe UI", 10, "bold")
)

style.configure(
    "TEntry",
    padding=9,
    font=("Segoe UI", 10)
)

style.configure(
    "Primary.TButton",
    background=BLUE,
    foreground=WHITE,
    font=("Segoe UI", 10, "bold"),
    padding=(18, 10),
    borderwidth=0
)

style.map(
    "Primary.TButton",
    background=[
        ("active", "#24558D"),
        ("disabled", "#AAB8C8")
    ],
    foreground=[("disabled", "#EEEEEE")]
)

style.configure(
    "Green.TButton",
    background=GREEN,
    foreground=WHITE,
    font=("Segoe UI", 10, "bold"),
    padding=(18, 10),
    borderwidth=0
)

style.map(
    "Green.TButton",
    background=[
        ("active", "#146C43"),
        ("disabled", "#AAB8C8")
    ]
)

style.configure(
    "Secondary.TButton",
    background=LIGHT_BLUE,
    foreground=BLUE,
    font=("Segoe UI", 10, "bold"),
    padding=(15, 9),
    borderwidth=0
)

style.map(
    "Secondary.TButton",
    background=[("active", "#D5E3F4")]
)

style.configure(
    "Horizontal.TProgressbar",
    background=GREEN,
    troughcolor="#E1E8F0",
    borderwidth=0,
    thickness=9
)


# ==========================================
# HEADER
# ==========================================

header = tk.Frame(root, bg=BLUE, height=115)
header.pack(fill="x")
header.pack_propagate(False)

ttk.Label(
    header,
    text="BULK CERTIFICATE GENERATOR",
    style="Title.TLabel"
).pack(anchor="w", padx=35, pady=(24, 4))

ttk.Label(
    header,
    text="Generate personalized certificates quickly and easily",
    style="Subtitle.TLabel"
).pack(anchor="w", padx=37)


# ==========================================
# STEP INDICATOR
# ==========================================

step_frame = tk.Frame(root, bg=BG)
step_frame.pack(fill="x", padx=45, pady=(22, 10))

step_labels = []

for number, name in [
    (1, "Template"),
    (2, "Excel Data"),
    (3, "Generate")
]:
    label = tk.Label(
        step_frame,
        text=f"{number}. {name}",
        bg=BG,
        fg=GREY,
        font=("Segoe UI", 10, "bold")
    )
    label.pack(side="left", expand=True)
    step_labels.append(label)

navigation_progress = ttk.Progressbar(
    root,
    maximum=100,
    value=33,
    length=750
)
navigation_progress.pack(padx=45, fill="x")


# ==========================================
# PAGE CONTAINER
# ==========================================

page_area = tk.Frame(root, bg=BG)
page_area.pack(
    fill="both",
    expand=True,
    padx=35,
    pady=20
)

pages = {}


def create_card(page):
    card = ttk.Frame(
        page,
        style="Card.TFrame",
        padding=20
    )
    card.pack(fill="both", expand=True)
    return card


def show_page(number):

    for page in pages.values():
        page.pack_forget()

    pages[number].pack(fill="both", expand=True)

    navigation_progress["value"] = number * 100 / 3

    for index, label in enumerate(step_labels):

        if index + 1 == number:
            label.config(fg=BLUE)
        elif index + 1 < number:
            label.config(fg=GREEN)
        else:
            label.config(fg=GREY)


# ==========================================
# COMMON FUNCTIONS
# ==========================================

def browse_template():

    path = filedialog.askopenfilename(
        title="Select Word Certificate Template",
        filetypes=[("Word Documents", "*.docx")]
    )

    if path:
        selected_template.set(path)


def browse_excel():

    path = filedialog.askopenfilename(
        title="Select Excel Student File",
        filetypes=[("Excel Files", "*.xlsx")]
    )

    if path:
        selected_excel.set(path)


def browse_output():

    path = filedialog.askdirectory(
        title="Choose Certificate Output Folder"
    )

    if path:
        output_folder.set(path)


def validate_template():

    path = Path(selected_template.get().strip())

    if not path.is_file():
        messagebox.showerror(
            "Template Error",
            "Please select a valid Word template."
        )
        return False

    return True


def validate_excel():

    path = Path(selected_excel.get().strip())

    if not path.is_file():
        messagebox.showerror(
            "Excel Error",
            "Please select a valid Excel file."
        )
        return False

    try:
        data = pd.read_excel(path)

        required_columns = [
            "Student_Name",
            "Father_Name",
            "Grade",
            "Starting_Date",
            "Ending_Date"
        ]

        missing = [
            column for column in required_columns
            if column not in data.columns
        ]

        if missing:
            messagebox.showerror(
                "Missing Columns",
                "Missing Excel columns:\n"
                + "\n".join(missing)
            )
            return False

        if data.empty:
            messagebox.showerror(
                "Empty Excel File",
                "No student records found."
            )
            return False

    except Exception as error:
        messagebox.showerror("Excel Error", str(error))
        return False

    return True


def get_date():

    try:
        return datetime.strptime(
            issued_date.get().strip(),
            "%d/%m/%Y"
        )

    except ValueError:
        messagebox.showerror(
            "Invalid Date",
            "Please enter the date in DD/MM/YYYY format."
        )
        return None


# ==========================================
# STEP 1 - WORD TEMPLATE
# ==========================================

page1 = tk.Frame(page_area, bg=BG)
pages[1] = page1

card1 = create_card(page1)

ttk.Label(
    card1,
    text="Select Word Template",
    style="Heading.TLabel"
).pack(anchor="w")

ttk.Label(
    card1,
    text="Choose the certificate design you want to use.",
    style="Description.TLabel"
).pack(anchor="w", pady=(5, 25))


ttk.Label(
    card1,
    text="Word Template (.docx)",
    style="Field.TLabel"
).pack(anchor="w", pady=(0, 8))

template_row = ttk.Frame(card1, style="Card.TFrame")
template_row.pack(fill="x")

ttk.Entry(
    template_row,
    textvariable=selected_template
).pack(side="left", fill="x", expand=True, ipady=3)

ttk.Button(
    template_row,
    text="Browse",
    style="Secondary.TButton",
    command=browse_template
).pack(side="left", padx=(10, 0))


ttk.Label(
    card1,
    text="Default template: templates/template1.docx",
    style="Description.TLabel"
).pack(anchor="w", pady=12)


def preview_certificate():

    if not validate_template():
        return

    if not validate_excel():
        return

    date_value = get_date()

    if date_value is None:
        return

    try:
        processor.TEMPLATE_FILE = Path(
            selected_template.get()
        )

        data = pd.read_excel(selected_excel.get())

        valid_student = None

        for _, row in data.iterrows():

            student = row.to_dict()

            if not processor.validate_student_data(student):
                valid_student = student
                break

        if valid_student is None:
            messagebox.showerror(
                "Preview Error",
                "No valid student record found."
            )
            return

        preview_path = processor.generate_preview(
            valid_student,
            date_value
        )

        os.startfile(str(preview_path))

        messagebox.showinfo(
            "Preview Ready",
            "Certificate preview opened successfully."
        )

    except Exception as error:
        messagebox.showerror(
            "Preview Error",
            str(error)
        )


preview_row = ttk.Frame(card1, style="Card.TFrame")
preview_row.pack(fill="x", pady=(25, 10))

ttk.Button(
    preview_row,
    text="Preview Certificate",
    style="Green.TButton",
    command=preview_certificate
).pack(side="left")


def next_to_excel():

    if validate_template():
        show_page(2)


ttk.Button(
    card1,
    text="Next  →",
    style="Primary.TButton",
    command=next_to_excel
).pack(anchor="e", pady=(25, 0))


# ==========================================
# STEP 2 - EXCEL FILE
# ==========================================

page2 = tk.Frame(page_area, bg=BG)
pages[2] = page2

card2 = create_card(page2)

ttk.Label(
    card2,
    text="Select Excel Data",
    style="Heading.TLabel"
).pack(anchor="w")

ttk.Label(
    card2,
    text="Choose the Excel workbook containing student details.",
    style="Description.TLabel"
).pack(anchor="w", pady=(5, 25))


ttk.Label(
    card2,
    text="Student Excel File (.xlsx)",
    style="Field.TLabel"
).pack(anchor="w", pady=(0, 8))

excel_row = ttk.Frame(card2, style="Card.TFrame")
excel_row.pack(fill="x")

ttk.Entry(
    excel_row,
    textvariable=selected_excel
).pack(side="left", fill="x", expand=True, ipady=3)

ttk.Button(
    excel_row,
    text="Browse",
    style="Secondary.TButton",
    command=browse_excel
).pack(side="left", padx=(10, 0))


ttk.Label(
    card2,
    text="Required columns: Student_Name, Father_Name, Grade, "
         "Starting_Date, Ending_Date",
    style="Description.TLabel",
    wraplength=650
).pack(anchor="w", pady=15)


navigation2 = ttk.Frame(card2, style="Card.TFrame")
navigation2.pack(fill="x", pady=(45, 0))


ttk.Button(
    navigation2,
    text="← Back",
    style="Secondary.TButton",
    command=lambda: show_page(1)
).pack(side="left")


def next_to_generate():

    if validate_excel():
        show_page(3)


ttk.Button(
    navigation2,
    text="Next  →",
    style="Primary.TButton",
    command=next_to_generate
).pack(side="right")


# ==========================================
# STEP 3 - GENERATE CERTIFICATES
# ==========================================

page3 = tk.Frame(page_area, bg=BG)
pages[3] = page3

card3 = create_card(page3)

ttk.Label(
    card3,
    text="Generate Certificates",
    style="Heading.TLabel"
).pack(anchor="w")

ttk.Label(
    card3,
    text="Confirm the issue date and choose where certificates "
         "will be saved.",
    style="Description.TLabel",
    wraplength=650
).pack(anchor="w", pady=(5, 22))


ttk.Label(
    card3,
    text="Issued Date (DD/MM/YYYY)",
    style="Field.TLabel"
).pack(anchor="w", pady=(0, 8))

ttk.Entry(
    card3,
    textvariable=issued_date,
    width=30
).pack(anchor="w", ipady=3)


ttk.Label(
    card3,
    text="Certificate Output Location",
    style="Field.TLabel"
).pack(anchor="w", pady=(22, 8))

output_row = ttk.Frame(card3, style="Card.TFrame")
output_row.pack(fill="x")

ttk.Entry(
    output_row,
    textvariable=output_folder
).pack(side="left", fill="x", expand=True, ipady=3)

ttk.Button(
    output_row,
    text="Browse",
    style="Secondary.TButton",
    command=browse_output
).pack(side="left", padx=(10, 0))


# Generation progress

generation_progress = ttk.Progressbar(
    card3,
    maximum=100,
    mode="determinate"
)

generation_progress.pack(fill="x", pady=(12, 5))

progress_label = ttk.Label(
    card3,
    text="Ready to generate",
    style="Description.TLabel"
)
progress_label.pack(anchor="w")

status_label = ttk.Label(
    card3,
    text="",
    style="Description.TLabel"
)
status_label.pack(anchor="w", pady=5)


def update_progress(current, total):

    generation_progress["value"] = current / total * 100

    progress_label.config(
        text=f"Processing: {current} of {total} records"
    )

    root.update_idletasks()


def update_status(message):

    status_label.config(text=message)
    root.update_idletasks()


def generate_certificates():

    if not validate_template():
        return

    if not validate_excel():
        return

    date_value = get_date()

    if date_value is None:
        return

    folder = Path(output_folder.get().strip())

    if not folder.is_dir():
        messagebox.showerror(
            "Output Folder Error",
            "Please select an existing output folder."
        )
        return

    generate_button.config(state="disabled")
    generation_progress["value"] = 0

    progress_label.config(text="Starting generation...")
    status_label.config(text="Please wait...")

    try:

        processor.TEMPLATE_FILE = Path(
            selected_template.get()
        )

        processor.CERTIFICATE_DIR = folder
        certificate_main.CERTIFICATE_DIR = folder

        result = certificate_main.main(
            excel_file=selected_excel.get(),
            template_file=selected_template.get(),
            issued_date=date_value,
            progress_callback=update_progress,
            status_callback=update_status
        )

        generation_progress["value"] = 100
        progress_label.config(text="Generation completed!")

        status_label.config(
            text="Certificates saved successfully."
        )

        messagebox.showinfo(
            "Generation Complete",
            f"Total Records: {result['total']}\n"
            f"Generated/Regenerated: {result['generated']}\n"
            f"Updated: {result['updated']}\n"
            f"Skipped: {result['skipped']}\n"
            f"Failed: {result['failed']}\n\n"
            f"Certificates:\n{folder}\n\n"
            f"Report:\n{result['report']}"
        )

    except Exception as error:

        messagebox.showerror(
            "Generation Error",
            str(error)
        )

        status_label.config(text="Generation failed.")

    finally:
        generate_button.config(state="normal")


generate_button = ttk.Button(
    card3,
    text="Generate Certificates",
    style="Green.TButton",
    command=generate_certificates
)

generate_button.pack(anchor="e", pady=(8, 3))


ttk.Button(
    card3,
    text="← Back",
    style="Secondary.TButton",
    command=lambda: show_page(2)
).pack(anchor="w", pady=(10, 0))


# ==========================================
# FOOTER
# ==========================================

footer = tk.Frame(root, bg=BG)
footer.pack(fill="x", pady=(0, 12))

tk.Label(
    footer,
    text="Digol Technologies",
    bg=BG,
    fg=BLUE,
    font=("Segoe UI", 9, "bold")
).pack()

tk.Label(
    footer,
    text="Bulk Certificate Generator",
    bg=BG,
    fg=GREY,
    font=("Segoe UI", 8)
).pack()


# ==========================================
# START APPLICATION
# ==========================================

show_page(1)

root.mainloop()
