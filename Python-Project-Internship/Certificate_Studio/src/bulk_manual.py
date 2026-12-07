
import tkinter as tk
from tkinter import ttk, messagebox
from pathlib import Path


class ManualEntryPage(ttk.Frame):

    def __init__(self, parent, on_preview):

        super().__init__(parent)

        self.on_preview = on_preview
        self.participants = []

        self.project_folder = Path(__file__).resolve().parent.parent
        self.template_folder = (
            self.project_folder / "assets" / "templates"
        )

        self.create_page()

    def create_page(self):

        self.columnconfigure(0, weight=1)

        title = ttk.Label(
            self,
            text="Manual Student Entry",
            font=("Arial", 20, "bold")
        )
        title.grid(row=0, column=0, pady=15)

        # Batch name
        ttk.Label(self, text="Batch Name").grid(
            row=1, column=0, sticky="w", padx=20
        )

        self.batch_entry = ttk.Entry(self, width=40)
        self.batch_entry.grid(
            row=2, column=0, sticky="ew", padx=20, pady=5
        )

        # Template selection
        ttk.Label(self, text="Select Certificate Template").grid(
            row=3, column=0, sticky="w", padx=20
        )

        self.template_var = tk.StringVar(value="elegant.png")

        self.template_box = ttk.Combobox(
            self,
            textvariable=self.template_var,
            values=[
                "elegant.png",
                "art.png",
                "design.png",
                "sport.png"
            ],
            state="readonly"
        )

        self.template_box.grid(
            row=4, column=0, sticky="ew", padx=20, pady=5
        )

        # Student details
        ttk.Label(
            self,
            text="Student Name"
        ).grid(row=5, column=0, sticky="w", padx=20)

        self.name_entry = ttk.Entry(self)
        self.name_entry.grid(
            row=6, column=0, sticky="ew", padx=20, pady=5
        )

        ttk.Label(
            self,
            text="Course / Activity"
        ).grid(row=7, column=0, sticky="w", padx=20)

        self.course_entry = ttk.Entry(self)
        self.course_entry.grid(
            row=8, column=0, sticky="ew", padx=20, pady=5
        )

        ttk.Label(
            self,
            text="Date"
        ).grid(row=9, column=0, sticky="w", padx=20)

        self.date_entry = ttk.Entry(self)
        self.date_entry.grid(
            row=10, column=0, sticky="ew", padx=20, pady=5
        )

        # Add student button
        ttk.Button(
            self,
            text="Add Student",
            command=self.add_student
        ).grid(row=11, column=0, pady=12)

        # Student list
        ttk.Label(
            self,
            text="Added Students"
        ).grid(row=12, column=0, sticky="w", padx=20)

        self.student_list = tk.Listbox(
            self,
            height=7
        )
        self.student_list.grid(
            row=13, column=0, sticky="ew", padx=20, pady=5
        )

        # Remove student
        ttk.Button(
            self,
            text="Remove Selected Student",
            command=self.remove_student
        ).grid(row=14, column=0, pady=5)

        # Preview button
        ttk.Button(
            self,
            text="Preview Students",
            command=self.open_preview
        ).grid(row=15, column=0, pady=15)

    def add_student(self):

        name = self.name_entry.get().strip()
        course = self.course_entry.get().strip()
        date = self.date_entry.get().strip()

        if not name or not course or not date:
            messagebox.showwarning(
                "Missing Details",
                "Please enter name, course and date."
            )
            return

        student = {
            "Name": name,
            "Course": course,
            "Date": date
        }

        self.participants.append(student)

        self.student_list.insert(
            tk.END,
            f"{name} - {course} - {date}"
        )

        self.name_entry.delete(0, tk.END)
        self.course_entry.delete(0, tk.END)
        self.date_entry.delete(0, tk.END)

        self.name_entry.focus()

    def remove_student(self):

        selected = self.student_list.curselection()

        if not selected:
            messagebox.showwarning(
                "Select Student",
                "Please select a student to remove."
            )
            return

        index = selected[0]

        self.student_list.delete(index)
        self.participants.pop(index)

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
                "Please add at least one student."
            )
            return

        template_path = (
            self.template_folder / self.template_var.get()
        )

        self.on_preview(
            batch_name,
            template_path,
            self.participants.copy()
        )
