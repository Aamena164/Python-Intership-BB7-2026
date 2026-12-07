
import tkinter as tk
from tkinter import ttk, messagebox
from pathlib import Path
import os

from PIL import ImageTk, Image

from .certificate import (
    create_certificate,
    create_certificate_image
)

from .bulk_csv import CSVImportPage
from .bulk_preview import BulkPreviewPage


class CertificateApp:

    # --------------------------------
    # COLOUR PALETTE
    # --------------------------------

    BG = "#F5EFF4"
    CARD = "#FFFAFC"
    TEXT = "#493746"
    WHITE = "#FFFFFF"

    PINK = "#D9A3BA"
    DARK_PINK = "#A85F80"

    LAVENDER = "#D5C3DF"
    PURPLE = "#85658F"
    DARK_PURPLE = "#503B5E"

    EMERALD = "#28745D"
    EMERALD_DARK = "#1D5948"

    DASHBOARD_TITLE = "#503B5E"
    DASHBOARD_CARD = "#F0E3EB"
    DASHBOARD_BUTTON = "#D5C3DF"

    HEADER_START = "#85608F"
    HEADER_MIDDLE = "#80566F"
    HEADER_END = "#B97891"

    def __init__(self, root):

        self.root = root
        self.root.title("Certificate Studio")
        self.root.state("zoomed")
        self.root.minsize(950, 650)
        self.root.configure(bg=self.BG)

        self.project_folder = Path(__file__).resolve().parent.parent

        self.template_folder = (
            self.project_folder / "assets" / "templates"
        )

        self.output_folder = (
            self.project_folder / "output"
        )

        self.templates = {
            "Elegant": "elegant.png",
            "Art": "art.png",
            "Design": "design.png",
            "Sport": "sport.png"
        }

        self.selected_template = tk.StringVar(
            value="Elegant"
        )

        self.current_page = None
        self.preview_image = None
        self.preview_resize_job = None

        self.setup_styles()
        self.create_header()
        self.create_navigation()

        self.content = tk.Frame(
            self.root,
            bg=self.BG
        )

        self.content.pack(
            fill="both",
            expand=True
        )

        self.create_welcome_page()
        self.create_dashboard()
        self.create_single_page()
        self.create_bulk_home()

        self.show_frame(self.welcome_frame)

    # --------------------------------
    # STYLES
    # --------------------------------

    def setup_styles(self):

        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "TLabel",
            background=self.BG,
            foreground=self.TEXT,
            font=("Georgia", 11)
        )

        style.configure(
            "TButton",
            background=self.LAVENDER,
            foreground=self.DARK_PURPLE,
            font=("Georgia", 10, "bold"),
            padding=8,
            borderwidth=0
        )

        style.map(
            "TButton",
            background=[("active", self.PINK)],
            foreground=[("active", self.DARK_PURPLE)]
        )

        style.configure(
            "TCombobox",
            fieldbackground=self.CARD,
            background=self.LAVENDER,
            foreground=self.TEXT,
            padding=7
        )

    # --------------------------------
    # GRADIENT HEADER
    # --------------------------------

    def hex_to_rgb(self, color):

        color = color.lstrip("#")

        return tuple(
            int(color[i:i + 2], 16)
            for i in (0, 2, 4)
        )

    def mix_color(self, start, end, ratio):

        start_rgb = self.hex_to_rgb(start)
        end_rgb = self.hex_to_rgb(end)

        result = tuple(
            int(
                start_rgb[i] +
                (end_rgb[i] - start_rgb[i]) * ratio
            )
            for i in range(3)
        )

        return "#{:02x}{:02x}{:02x}".format(*result)

    def create_gradient(self, canvas, width, height):

        for x in range(width):

            ratio = x / max(width - 1, 1)

            if ratio <= 0.5:

                color = self.mix_color(
                    self.HEADER_START,
                    self.HEADER_MIDDLE,
                    ratio * 2
                )

            else:

                color = self.mix_color(
                    self.HEADER_MIDDLE,
                    self.HEADER_END,
                    (ratio - 0.5) * 2
                )

            canvas.create_line(
                x, 0, x, height,
                fill=color
            )

    def create_header(self):

        self.header = tk.Canvas(
            self.root,
            height=115,
            highlightthickness=0,
            bd=0
        )

        self.header.pack(fill="x")

        self.header.bind(
            "<Configure>",
            self.draw_header
        )

    def draw_header(self, event=None):

        width = self.header.winfo_width()
        height = self.header.winfo_height()

        if width <= 1:
            return

        self.header.delete("all")

        self.create_gradient(
            self.header,
            width,
            height
        )

        self.header.create_text(
            width // 2,
            38,
            text="✧  Certificate Studio  ✧",
            font=("Georgia", 27, "bold"),
            fill=self.WHITE
        )

        self.header.create_text(
            width // 2,
            77,
            text="Create something beautiful, one certificate at a time",
            font=("Georgia", 11, "italic"),
            fill="#F9EAF1"
        )

    # --------------------------------
    # NAVIGATION
    # --------------------------------

    def create_navigation(self):

        navigation = tk.Frame(
            self.root,
            bg=self.LAVENDER
        )

        navigation.pack(fill="x")

        buttons = [
            ("Home", self.show_welcome),
            ("Dashboard", self.show_dashboard),
            ("Single Certificate", self.show_single_page),
            ("Bulk Certificates", self.show_bulk_home)
        ]

        for text, command in buttons:

            tk.Button(
                navigation,
                text=text,
                command=command,
                font=("Georgia", 10, "bold"),
                bg=self.LAVENDER,
                fg=self.DARK_PURPLE,
                activebackground=self.PINK,
                activeforeground=self.DARK_PURPLE,
                relief="flat",
                cursor="hand2",
                padx=16,
                pady=9
            ).pack(
                side="left",
                padx=5,
                pady=4
            )

    # --------------------------------
    # PAGE MANAGEMENT
    # --------------------------------

    def show_frame(self, frame):

        for child in self.content.winfo_children():
            child.pack_forget()

        frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=12
        )

        self.current_page = frame

    def show_welcome(self):
        self.show_frame(self.welcome_frame)

    def show_dashboard(self):
        self.show_frame(self.dashboard_frame)

    def show_single_page(self):

        self.show_frame(self.single_frame)
        self.root.after_idle(self.show_preview)

    def show_bulk_home(self):
        self.show_frame(self.bulk_home_frame)

    # --------------------------------
    # WELCOME PAGE
    # --------------------------------

    def create_welcome_page(self):

        self.welcome_frame = tk.Frame(
            self.content,
            bg=self.BG
        )

        card = tk.Frame(
            self.welcome_frame,
            bg=self.CARD,
            highlightbackground=self.PINK,
            highlightthickness=2
        )

        card.pack(
            expand=True,
            fill="both",
            padx=65,
            pady=20
        )

        tk.Label(
            card,
            text="Welcome to",
            font=("Georgia", 19, "italic"),
            fg=self.PURPLE,
            bg=self.CARD
        ).pack(pady=(55, 5))

        tk.Label(
            card,
            text="Certificate Studio",
            font=("Georgia", 34, "bold"),
            fg=self.DARK_PURPLE,
            bg=self.CARD
        ).pack(pady=5)

        tk.Label(
            card,
            text="✧  Create  •  Personalize  •  Celebrate  ✧",
            font=("Georgia", 13, "italic"),
            fg=self.EMERALD,
            bg=self.CARD
        ).pack(pady=12)

        introduction = (
            "Create beautiful, personalized certificates with ease.\n\n"
            "Choose from different certificate designs, add participant "
            "details\nand preview your certificate before saving it.\n\n"
            "Create one certificate at a time or generate multiple "
            "certificates\nusing a CSV student list."
        )

        tk.Label(
            card,
            text=introduction,
            font=("Georgia", 12),
            fg=self.TEXT,
            bg=self.CARD,
            justify="center",
            wraplength=750
        ).pack(pady=18)

        tk.Button(
            card,
            text="Start Creating  →",
            command=self.show_dashboard,
            font=("Georgia", 13, "bold"),
            bg=self.EMERALD,
            fg=self.WHITE,
            activebackground=self.EMERALD_DARK,
            activeforeground=self.WHITE,
            relief="flat",
            cursor="hand2",
            padx=35,
            pady=13
        ).pack(pady=20)

        tk.Label(
            card,
            text="Made with care  ♡",
            font=("Georgia", 10, "italic"),
            fg=self.PURPLE,
            bg=self.CARD
        ).pack(pady=5)

    # --------------------------------
    # DASHBOARD
    # --------------------------------

    def create_dashboard(self):

        self.dashboard_frame = tk.Frame(
            self.content,
            bg=self.BG
        )

        tk.Label(
            self.dashboard_frame,
            text="Your Creative Space",
            font=("Georgia", 25, "bold"),
            fg=self.DASHBOARD_TITLE,
            bg=self.BG
        ).pack(pady=(35, 8))

        tk.Label(
            self.dashboard_frame,
            text="What would you like to create today?",
            font=("Georgia", 12, "italic"),
            fg=self.EMERALD,
            bg=self.BG
        ).pack(pady=(0, 25))

        cards = tk.Frame(
            self.dashboard_frame,
            bg=self.BG
        )

        cards.pack(expand=True)

        self.create_dashboard_card(
            cards,
            "Single Certificate",
            "Create one personalized certificate\nwith a live preview.",
            self.show_single_page,
            0
        )

        self.create_dashboard_card(
            cards,
            "Bulk Certificates",
            "Import student details from a CSV\nand preview each certificate.",
            self.show_bulk_home,
            1
        )

        self.create_dashboard_card(
            cards,
            "View Generated Certificates",
            "Open the folder containing your\nsaved certificates.",
            self.open_output_folder,
            2
        )

    def create_dashboard_card(
        self,
        parent,
        title,
        description,
        command,
        column
    ):

        card = tk.Frame(
            parent,
            bg=self.DASHBOARD_CARD,
            highlightbackground=self.PINK,
            highlightthickness=1,
            width=265,
            height=230
        )

        card.grid(
            row=0,
            column=column,
            padx=12,
            pady=15
        )

        card.pack_propagate(False)

        tk.Label(
            card,
            text=title,
            font=("Georgia", 15, "bold"),
            fg=self.DASHBOARD_TITLE,
            bg=self.DASHBOARD_CARD,
            wraplength=220
        ).pack(pady=(35, 15))

        tk.Label(
            card,
            text=description,
            font=("Georgia", 10),
            fg=self.TEXT,
            bg=self.DASHBOARD_CARD,
            justify="center"
        ).pack(pady=5)

        tk.Button(
            card,
            text="Open",
            command=command,
            font=("Georgia", 10, "bold"),
            bg=self.DASHBOARD_BUTTON,
            fg=self.DARK_PURPLE,
            activebackground=self.PINK,
            relief="flat",
            cursor="hand2",
            padx=25,
            pady=8
        ).pack(pady=20)

    # --------------------------------
    # BULK HOME PAGE
    # --------------------------------

    def create_bulk_home(self):

        self.bulk_home_frame = tk.Frame(
            self.content,
            bg=self.BG
        )

        card = tk.Frame(
            self.bulk_home_frame,
            bg=self.CARD,
            highlightbackground=self.PINK,
            highlightthickness=2
        )

        card.pack(
            expand=True,
            fill="both",
            padx=100,
            pady=25
        )

        tk.Label(
            card,
            text="Bulk Certificate Generator",
            font=("Georgia", 24, "bold"),
            fg=self.DARK_PURPLE,
            bg=self.CARD
        ).pack(pady=(55, 15))

        tk.Label(
            card,
            text="Create multiple certificates from your student list.",
            font=("Georgia", 12, "italic"),
            fg=self.EMERALD,
            bg=self.CARD
        ).pack(pady=10)

        tk.Label(
            card,
            text="Your CSV file should contain Name, Course and Date.",
            font=("Georgia", 11),
            fg=self.TEXT,
            bg=self.CARD
        ).pack(pady=10)

        tk.Button(
            card,
            text="Import Students from CSV",
            command=self.open_csv_page,
            font=("Georgia", 13, "bold"),
            bg=self.EMERALD,
            fg=self.WHITE,
            activebackground=self.EMERALD_DARK,
            activeforeground=self.WHITE,
            relief="flat",
            cursor="hand2",
            padx=25,
            pady=13
        ).pack(pady=25)

        tk.Button(
            card,
            text="← Back to Dashboard",
            command=self.show_dashboard,
            font=("Georgia", 10),
            bg=self.LAVENDER,
            fg=self.DARK_PURPLE,
            relief="flat",
            cursor="hand2",
            padx=15,
            pady=8
        ).pack(pady=5)

    def open_csv_page(self):

        self.csv_frame = CSVImportPage(
            self.content,
            self.show_bulk_preview
        )

        self.show_frame(self.csv_frame)

    def show_bulk_preview(
        self,
        batch_name,
        template_path,
        participants
    ):

        source_page = self.current_page

        self.preview_frame = BulkPreviewPage(
            self.content,
            batch_name,
            template_path,
            participants,
            lambda: self.show_frame(source_page)
        )

        self.show_frame(self.preview_frame)

    # --------------------------------
    # SINGLE CERTIFICATE PAGE
    # --------------------------------

    def create_single_page(self):

        self.single_frame = tk.Frame(
            self.content,
            bg=self.BG
        )

        left_card = tk.Frame(
            self.single_frame,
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
        # HORIZONTAL BOTTOM BUTTONS
        # --------------------------------

        button_frame = tk.Frame(
            left_card,
            bg=self.CARD
        )

        button_frame.pack(
            side="bottom",
            fill="x",
            padx=15,
            pady=12
        )

        tk.Button(
            button_frame,
            text="← Back",
            font=("Georgia", 10, "bold"),
            bg=self.LAVENDER,
            fg=self.DARK_PURPLE,
            activebackground=self.PINK,
            relief="flat",
            cursor="hand2",
            command=self.show_dashboard,
            pady=10
        ).pack(
            side="left",
            fill="x",
            expand=True,
            padx=(0, 5)
        )

        tk.Button(
            button_frame,
            text="Generate ✧",
            font=("Georgia", 10, "bold"),
            bg=self.EMERALD,
            fg=self.WHITE,
            activebackground=self.EMERALD_DARK,
            activeforeground=self.WHITE,
            relief="flat",
            cursor="hand2",
            command=self.generate_certificate,
            pady=10
        ).pack(
            side="left",
            fill="x",
            expand=True,
            padx=(5, 0)
        )

        # --------------------------------
        # LEFT CARD CONTENT
        # --------------------------------

        tk.Label(
            left_card,
            text="Your Certificate",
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
            text="Enter the details below",
            font=("Georgia", 10, "italic"),
            fg=self.PURPLE,
            bg=self.CARD
        ).pack(
            anchor="w",
            padx=22,
            pady=(0, 12)
        )

        self.add_label(left_card, "Choose a design")

        self.template_box = ttk.Combobox(
            left_card,
            textvariable=self.selected_template,
            values=list(self.templates.keys()),
            state="readonly",
            width=27
        )

        self.template_box.pack(
            padx=22,
            pady=(4, 10),
            anchor="w"
        )

        self.template_box.bind(
            "<<ComboboxSelected>>",
            self.change_template
        )

        self.add_label(left_card, "Participant Name")
        self.name_entry = self.create_entry(left_card)

        self.add_label(left_card, "Course / Activity")
        self.course_entry = self.create_entry(left_card)

        self.add_label(left_card, "Certificate Date")
        self.date_entry = self.create_entry(left_card)

        for entry in (
            self.name_entry,
            self.course_entry,
            self.date_entry
        ):

            entry.bind(
                "<KeyRelease>",
                self.update_live_preview
            )

        # --------------------------------
        # RIGHT PREVIEW CARD
        # --------------------------------

        right_card = tk.Frame(
            self.single_frame,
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
            text="Live Preview",
            font=("Georgia", 20, "bold"),
            fg=self.DARK_PURPLE,
            bg=self.CARD
        ).pack(pady=(20, 4))

        tk.Label(
            right_card,
            text="Your certificate updates as you type ♡",
            font=("Georgia", 10, "italic"),
            fg=self.EMERALD,
            bg=self.CARD
        ).pack(pady=(0, 8))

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
    # INPUT FIELDS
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
            pady=(4, 10),
            ipady=7
        )

        return entry

    # --------------------------------
    # LIVE PREVIEW
    # --------------------------------

    def change_template(self, event=None):
        self.show_preview()

    def update_live_preview(self, event=None):
        self.show_preview()

    def resize_preview(self, event=None):

        if self.preview_resize_job is not None:

            try:
                self.root.after_cancel(
                    self.preview_resize_job
                )
            except tk.TclError:
                pass

        self.preview_resize_job = self.root.after(
            150,
            self.show_preview
        )

    def show_preview(self):

        self.preview_resize_job = None

        if not hasattr(self, "image_label"):
            return

        if not self.single_frame.winfo_ismapped():
            return

        filename = self.templates[
            self.selected_template.get()
        ]

        template_path = self.template_folder / filename

        try:

            image = create_certificate_image(
                template_path,
                self.name_entry.get().strip(),
                self.course_entry.get().strip(),
                self.date_entry.get().strip()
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

            self.preview_image = ImageTk.PhotoImage(image)

            self.image_label.config(
                image=self.preview_image,
                text=""
            )

        except FileNotFoundError:

            self.image_label.config(
                image="",
                text=f"Template not found:\n{filename}",
                fg="red"
            )

        except Exception as error:

            self.image_label.config(
                image="",
                text=f"Preview error:\n{error}",
                fg="red"
            )

    # --------------------------------
    # GENERATE SINGLE CERTIFICATE
    # --------------------------------

    def generate_certificate(self):

        name = self.name_entry.get().strip()
        course = self.course_entry.get().strip()
        date = self.date_entry.get().strip()

        if not name or not course or not date:

            messagebox.showwarning(
                "Missing Details",
                "Please fill in all three fields."
            )
            return

        filename = self.templates[
            self.selected_template.get()
        ]

        template_path = self.template_folder / filename

        try:

            saved_path = create_certificate(
                template_path,
                name,
                course,
                date,
                self.output_folder
            )

            messagebox.showinfo(
                "Certificate Created",
                f"Certificate saved successfully!\n\n{saved_path}"
            )

        except Exception as error:

            messagebox.showerror(
                "Generation Error",
                str(error)
            )

    # --------------------------------
    # VIEW GENERATED CERTIFICATES
    # --------------------------------

    def open_output_folder(self):

        self.output_folder.mkdir(
            parents=True,
            exist_ok=True
        )

        try:
            os.startfile(self.output_folder)

        except Exception as error:

            messagebox.showerror(
                "Folder Error",
                str(error)
            )
