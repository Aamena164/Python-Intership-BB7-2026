
import tkinter as tk
from tkinter import messagebox
from pathlib import Path

from PIL import ImageTk, Image

from .certificate import create_certificate_image
from .bulk_generator import generate_bulk_certificates


class BulkPreviewPage(tk.Frame):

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

    def __init__(
        self,
        parent,
        batch_name,
        template_path,
        participants,
        on_back
    ):

        super().__init__(parent, bg=self.BG)

        self.batch_name = batch_name
        self.template_path = Path(template_path)
        self.participants = participants
        self.on_back = on_back

        self.current_index = 0
        self.preview_photo = None
        self.resize_job = None

        self.create_page()

        self.after_idle(self.show_student)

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

        # LEFT CONTROL CARD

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

        # --------------------------------
        # BOTTOM BUTTONS
        # --------------------------------

        bottom_frame = tk.Frame(
            left_card,
            bg=self.CARD
        )

        bottom_frame.pack(
            side="bottom",
            fill="x",
            padx=12,
            pady=(5, 12)
        )

        # Previous, Next and Generate All in one row

        button_row = tk.Frame(
            bottom_frame,
            bg=self.CARD
        )

        button_row.pack(
            fill="x",
            pady=(0, 8)
        )

        self.previous_button = tk.Button(
            button_row,
            text="← Previous",
            font=("Georgia", 9, "bold"),
            bg=self.LAVENDER,
            fg=self.DARK_PURPLE,
            activebackground=self.PINK,
            relief="flat",
            cursor="hand2",
            command=self.previous_student,
            padx=8,
            pady=9
        )

        self.previous_button.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(0, 3)
        )

        self.next_button = tk.Button(
            button_row,
            text="Next →",
            font=("Georgia", 9, "bold"),
            bg=self.LAVENDER,
            fg=self.DARK_PURPLE,
            activebackground=self.PINK,
            relief="flat",
            cursor="hand2",
            command=self.next_student,
            padx=8,
            pady=9
        )

        self.next_button.pack(
            side="left",
            fill="x",
            expand=True,
            padx=3
        )

        self.generate_button = tk.Button(
            button_row,
            text="Generate All ✧",
            font=("Georgia", 9, "bold"),
            bg=self.EMERALD,
            fg=self.WHITE,
            activebackground=self.EMERALD_DARK,
            activeforeground=self.WHITE,
            relief="flat",
            cursor="hand2",
            command=self.generate_all,
            padx=8,
            pady=9
        )

        self.generate_button.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(3, 0)
        )

        # Back button below the row

        tk.Button(
            bottom_frame,
            text="← Back to CSV Import",
            font=("Georgia", 10, "bold"),
            bg=self.LAVENDER,
            fg=self.DARK_PURPLE,
            activebackground=self.PINK,
            relief="flat",
            cursor="hand2",
            command=self.go_back,
            pady=9
        ).pack(
            fill="x"
        )

        # --------------------------------
        # HEADING
        # --------------------------------

        tk.Label(
            left_card,
            text="Bulk Certificate",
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
            text="Review each student's certificate",
            font=("Georgia", 10, "italic"),
            fg=self.PURPLE,
            bg=self.CARD
        ).pack(
            anchor="w",
            padx=22,
            pady=(0, 15)
        )

        # --------------------------------
        # BATCH INFORMATION
        # --------------------------------

        tk.Label(
            left_card,
            text="Batch Name",
            font=("Georgia", 10, "bold"),
            fg=self.DARK_PURPLE,
            bg=self.CARD
        ).pack(
            anchor="w",
            padx=22
        )

        tk.Label(
            left_card,
            text=self.batch_name,
            font=("Georgia", 11),
            fg=self.TEXT,
            bg="#F5EEF5",
            anchor="w",
            padx=10,
            pady=8
        ).pack(
            fill="x",
            padx=22,
            pady=(4, 12)
        )

        # --------------------------------
        # STUDENT PREVIEW COUNTER
        # --------------------------------

        self.count_label = tk.Label(
            left_card,
            text=f"Student Preview: 1 of {len(self.participants)}",
            font=("Georgia", 11, "bold"),
            fg=self.DARK_PINK,
            bg=self.CARD,
            anchor="w"
        )

        self.count_label.pack(
            anchor="w",
            padx=22,
            pady=(0, 12)
        )

        # --------------------------------
        # STUDENT DETAILS
        # --------------------------------

        self.details_label = tk.Label(
            left_card,
            text="",
            font=("Georgia", 10),
            fg=self.TEXT,
            bg=self.CARD,
            justify="left",
            anchor="w",
            wraplength=295
        )

        self.details_label.pack(
            anchor="w",
            padx=22,
            pady=(0, 15)
        )

        # --------------------------------
        # RIGHT PREVIEW CARD
        # --------------------------------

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

        self.preview_area = right_card

        right_card.bind(
            "<Configure>",
            self.resize_preview
        )

        tk.Label(
            right_card,
            text="Certificate Preview",
            font=("Georgia", 20, "bold"),
            fg=self.DARK_PURPLE,
            bg=self.CARD
        ).pack(
            pady=(20, 4)
        )

        tk.Label(
            right_card,
            text="Review the certificate before generating the batch ♡",
            font=("Georgia", 10, "italic"),
            fg=self.EMERALD,
            bg=self.CARD
        ).pack(
            pady=(0, 8)
        )

        self.image_label = tk.Label(
            right_card,
            bg=self.CARD
        )

        self.image_label.pack(
            fill="both",
            expand=True,
            padx=12,
            pady=10
        )

    # --------------------------------
    # RESIZE PREVIEW
    # --------------------------------

    def resize_preview(self, event=None):

        if self.resize_job is not None:

            try:
                self.after_cancel(self.resize_job)
            except tk.TclError:
                pass

        self.resize_job = self.after(
            150,
            self.show_student
        )

    # --------------------------------
    # SHOW CURRENT STUDENT
    # --------------------------------

    def show_student(self):

        self.resize_job = None

        if not self.participants:
            return

        student = self.participants[self.current_index]

        # Update student counter

        self.count_label.config(
            text=(
                f"Student Preview: "
                f"{self.current_index + 1} "
                f"of {len(self.participants)}"
            )
        )

        # Update student details

        self.details_label.config(
            text=(
                f'Name: {student["Name"]}\n\n'
                f'Course: {student["Course"]}\n\n'
                f'Date: {student["Date"]}'
            )
        )

        try:

            image = create_certificate_image(
                self.template_path,
                student["Name"],
                student["Course"],
                student["Date"]
            )

            available_width = (
                self.preview_area.winfo_width() - 45
            )

            available_height = (
                self.preview_area.winfo_height() - 100
            )

            if available_width < 100 or available_height < 100:
                return

            image.thumbnail(
                (available_width, available_height),
                Image.Resampling.LANCZOS
            )

            self.preview_photo = ImageTk.PhotoImage(image)

            self.image_label.config(
                image=self.preview_photo,
                text=""
            )

            # Enable and disable navigation buttons

            self.previous_button.config(
                state=(
                    "normal"
                    if self.current_index > 0
                    else "disabled"
                )
            )

            self.next_button.config(
                state=(
                    "normal"
                    if self.current_index < len(self.participants) - 1
                    else "disabled"
                )
            )

        except Exception as error:

            messagebox.showerror(
                "Preview Error",
                str(error)
            )

    # --------------------------------
    # NEXT STUDENT
    # --------------------------------

    def next_student(self):

        if self.current_index < len(self.participants) - 1:

            self.current_index += 1
            self.show_student()

    # --------------------------------
    # PREVIOUS STUDENT
    # --------------------------------

    def previous_student(self):

        if self.current_index > 0:

            self.current_index -= 1
            self.show_student()

    # --------------------------------
    # GENERATE ALL CERTIFICATES
    # --------------------------------

    def generate_all(self):

        if not self.participants:

            messagebox.showwarning(
                "No Students",
                "No students are available."
            )
            return

        confirm = messagebox.askyesno(
            "Generate Certificates",
            (
                f"Generate {len(self.participants)} "
                f"certificates for this batch?"
            )
        )

        if not confirm:
            return

        self.generate_button.config(
            state="disabled"
        )

        try:

            generated_files = generate_bulk_certificates(
                self.participants,
                self.template_path,
                self.batch_name
            )

            if generated_files:

                output_folder = Path(
                    generated_files[0]
                ).parent

                messagebox.showinfo(
                    "Generation Complete",
                    (
                        f"{len(generated_files)} certificates "
                        f"generated successfully!\n\n"
                        f"Saved in:\n{output_folder}"
                    )
                )

        except Exception as error:

            messagebox.showerror(
                "Generation Error",
                str(error)
            )

        finally:

            self.generate_button.config(
                state="normal"
            )

    # --------------------------------
    # BACK
    # --------------------------------

    def go_back(self):

        self.on_back()
