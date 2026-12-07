
import tkinter as tk
import csv

from tkinter import ttk, messagebox, filedialog
from pathlib import Path


class CSVImportPage(ttk.Frame):

    BG = "#F5EFF4"
    CARD = "#FFFAFC"
    TEXT = "#493746"
    PINK = "#D9A3BA"
    DARK_PINK = "#A85F80"
    LAVENDER = "#D5C3DF"
    PURPLE = "#85658F"
    DARK_PURPLE = "#503B5E"
    EMERALD = "#28745D"
    EMERALD_DARK = "#1D5948"
    WHITE = "#FFFFFF"

    def __init__(self, parent, on_preview):

        super().__init__(parent)

        self.on_preview = on_preview
        self.participants = []
        self.csv_path = None

        self.project_folder = Path(__file__).resolve().parent.parent
        self.template_folder = (
            self.project_folder / "assets" / "templates"
        )

        self.configure(style="TFrame")

        self.create_page()

    # --------------------------------
    # PAGE DESIGN
    # --------------------------------

    def create_page(self):

        self.columnconfigure(0, weight=1)
        self.rowconfigure(0, weight=1)

        self.main_frame = tk.Frame(
            self,
            bg=self.BG
        )

        self.main_frame.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=5,
            pady=5
        )

        # LEFT CARD
        left_card = tk.Frame(
            self.main_frame,
            bg=self.CARD,
            highlightbackground=self.PINK,
            highlightthickness=2,
            width=355
        )

        left_card.pack(
            side="left",
            fill="y",
            padx=(0, 15)
        )

        left_card.pack_propagate(False)

        # Bottom buttons first
        tk.Button(
            left_card,
            text="← Back",
            font=("Georgia", 10, "bold"),
            bg=self.LAVENDER,
            fg=self.DARK_PURPLE,
            activebackground=self.PINK,
            relief="flat",
            cursor="hand2",
            command=self.go_back,
            pady=9
        ).pack(
            side="bottom",
            padx=20,
            pady=(4, 12),
            fill="x"
        )

        tk.Button(
            left_card,
            text="Preview Students  ✧",
            font=("Georgia", 11, "bold"),
            bg=self.EMERALD,
            fg=self.WHITE,
            activebackground=self.EMERALD_DARK,
            activeforeground=self.WHITE,
            relief="flat",
            cursor="hand2",
            command=self.open_preview,
            pady=11
        ).pack(
            side="bottom",
            padx=20,
            pady=(8, 4),
            fill="x"
        )

        tk.Label(
            left_card,
            text="Bulk Certificates",
            font=("Georgia", 20, "bold"),
            fg=self.DARK_PURPLE,
            bg=self.CARD
        ).pack(
            anchor="w",
            padx=22,
            pady=(20, 4)
        )

        tk.Label(
            left_card,
            text="Prepare your certificate batch",
            font=("Georgia", 10, "italic"),
            fg=self.PURPLE,
            bg=self.CARD
        ).pack(
            anchor="w",
            padx=22,
            pady=(0, 15)
        )

        self.add_label(left_card, "Batch Name")

        self.batch_entry = self.create_entry(left_card)

        self.add_label(left_card, "Choose Certificate Design")

        self.template_var = tk.StringVar(value="elegant.png")

        self.template_box = ttk.Combobox(
            left_card,
            textvariable=self.template_var,
            values=[
                "elegant.png",
                "art.png",
                "design.png",
                "sport.png"
            ],
            state="readonly",
            width=27
        )

        self.template_box.pack(
            padx=22,
            pady=(4, 10),
            anchor="w"
        )

        # RIGHT CARD
        right_card = tk.Frame(
            self.main_frame,
            bg=self.CARD,
            highlightbackground=self.LAVENDER,
            highlightthickness=2
        )

        right_card.pack(
            side="right",
            fill="both",
            expand=True
        )

        tk.Label(
            right_card,
            text="Import Student Data",
            font=("Georgia", 20, "bold"),
            fg=self.DARK_PURPLE,
            bg=self.CARD
        ).pack(pady=(20, 4))

        tk.Label(
            right_card,
            text="Choose a CSV file containing Name, Course and Date",
            font=("Georgia", 10, "italic"),
            fg=self.PURPLE,
            bg=self.CARD
        ).pack(pady=(0, 12))

        # CSV file entry and browse button
        file_frame = tk.Frame(
            right_card,
            bg=self.CARD
        )

        file_frame.pack(
            fill="x",
            padx=20,
            pady=8
        )

        self.file_entry = tk.Entry(
            file_frame,
            font=("Georgia", 10),
            bg="#F5EEF5",
            fg=self.TEXT,
            relief="flat",
            highlightthickness=1,
            highlightbackground=self.LAVENDER,
            state="readonly"
        )

        self.file_entry.pack(
            side="left",
            fill="x",
            expand=True,
            ipady=8,
            padx=(0, 8)
        )

        tk.Button(
            file_frame,
            text="Browse CSV File",
            font=("Georgia", 9, "bold"),
            bg=self.LAVENDER,
            fg=self.DARK_PURPLE,
            activebackground=self.PINK,
            relief="flat",
            cursor="hand2",
            command=self.browse_csv,
            padx=12,
            pady=8
        ).pack(side="right")

        # Imported students
        tk.Label(
            right_card,
            text="Imported Students",
            font=("Georgia", 14, "bold"),
            fg=self.DARK_PURPLE,
            bg=self.CARD
        ).pack(
            anchor="w",
            padx=22,
            pady=(15, 5)
        )

        list_frame = tk.Frame(
            right_card,
            bg=self.CARD
        )

        list_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(0, 20)
        )

        scrollbar = ttk.Scrollbar(
            list_frame,
            orient="vertical"
        )

        scrollbar.pack(side="right", fill="y")

        self.student_list = tk.Listbox(
            list_frame,
            font=("Georgia", 10),
            bg="#F5EEF5",
            fg=self.TEXT,
            selectbackground=self.PINK,
            selectforeground=self.DARK_PURPLE,
            relief="flat",
            highlightthickness=1,
            highlightbackground=self.LAVENDER,
            yscrollcommand=scrollbar.set
        )

        self.student_list.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.config(
            command=self.student_list.yview
        )

        self.status_label = tk.Label(
            right_card,
            text="No students imported yet",
            font=("Georgia", 9, "italic"),
            fg=self.PURPLE,
            bg=self.CARD
        )

        self.status_label.pack(
            anchor="w",
            padx=22,
            pady=(0, 12)
        )

    # --------------------------------
    # INPUT DESIGN
    # --------------------------------

    def add_label(self, parent, text):

        tk.Label(
            parent,
            text=text,
            font=("Georgia", 10, "bold"),
            fg=self.DARK_PURPLE,
            bg=self.CARD
        ).pack(
            anchor="w",
            padx=22
        )

    def create_entry(self, parent):

        entry = tk.Entry(
            parent,
            font=("Georgia", 11),
            width=29,
            bg="#F5EEF5",
            fg=self.TEXT,
            insertbackground=self.EMERALD,
            relief="flat",
            highlightthickness=1,
            highlightbackground=self.LAVENDER,
            highlightcolor=self.PURPLE
        )

        entry.pack(
            padx=22,
            pady=(4, 12),
            ipady=7,
            anchor="w"
        )

        return entry

    # --------------------------------
    # BROWSE CSV
    # --------------------------------

    def browse_csv(self):

        file_path = filedialog.askopenfilename(
            title="Select Participants CSV",
            initialdir=self.project_folder / "data",
            filetypes=[
                ("CSV files", "*.csv"),
                ("All files", "*.*")
            ]
        )

        if not file_path:
            return

        try:

            with open(
                file_path,
                "r",
                newline="",
                encoding="utf-8-sig"
            ) as file:

                reader = csv.DictReader(file)

                required_columns = {
                    "Name", "Course", "Date"
                }

                if not reader.fieldnames or not required_columns.issubset(
                    set(reader.fieldnames)
                ):
                    messagebox.showerror(
                        "Invalid CSV",
                        "CSV must contain these columns:\n"
                        "Name, Course, Date"
                    )
                    return

                participants = []

                for row_number, row in enumerate(reader, start=2):

                    student = {
                        "Name": (row.get("Name") or "").strip(),
                        "Course": (row.get("Course") or "").strip(),
                        "Date": (row.get("Date") or "").strip()
                    }

                    if not all(student.values()):
                        raise ValueError(
                            f"Missing details in CSV row {row_number}."
                        )

                    participants.append(student)

                if not participants:
                    raise ValueError(
                        "The CSV file contains no student records."
                    )

            self.participants = participants
            self.csv_path = Path(file_path)

            self.student_list.delete(0, tk.END)

            for student in self.participants:
                self.student_list.insert(
                    tk.END,
                    f'{student["Name"]} - '
                    f'{student["Course"]} - '
                    f'{student["Date"]}'
                )

            self.file_entry.config(state="normal")
            self.file_entry.delete(0, tk.END)
            self.file_entry.insert(0, self.csv_path.name)
            self.file_entry.config(state="readonly")

            self.status_label.config(
                text=f"{len(self.participants)} students imported successfully"
            )

            messagebox.showinfo(
                "CSV Imported",
                f"{len(self.participants)} students imported successfully."
            )

        except (OSError, UnicodeError, csv.Error, ValueError) as error:

            messagebox.showerror(
                "CSV Error",
                str(error)
            )

    # --------------------------------
    # OPEN PREVIEW
    # --------------------------------

    def open_preview(self):

        batch_name = self.batch_entry.get().strip()

        if not batch_name:
            messagebox.showwarning(
                "Batch Name Required",
                "Please enter a batch name."
            )
            return

        if not self.participants:
            messagebox.showwarning(
                "No Students",
                "Please select a CSV file first."
            )
            return

        template_path = (
            self.template_folder / self.template_var.get()
        )

        if not template_path.exists():
            messagebox.showerror(
                "Template Missing",
                f"Template not found:\n{template_path}"
            )
            return

        self.on_preview(
            batch_name,
            template_path,
            self.participants.copy()
        )

    # --------------------------------
    # BACK
    # --------------------------------

    def go_back(self):

        messagebox.showinfo(
            "Bulk Certificates",
            "Use the dashboard to return to the main menu."
        )
