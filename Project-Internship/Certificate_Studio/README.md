# Certificate Studio

Certificate Studio is a Python-based desktop application developed using Tkinter and Pillow. It helps users create professional certificates individually or generate multiple certificates in one batch using a CSV file.

## 1.Student and project

- Student: Aamenaben Altafbhai Vohra
- SPU ID: 2024008415
- Project type: Python automation
- Internship: Python Development Internship
- Project Name:Certificate_Studio(Bulk Certificate Generator using Pillow)
- Domain: Python Programming

## 2.Project Overview

The application provides different certificate designs, custom text styling, live previews, and bulk certificate generation. It is designed to make certificate creation easier and faster.

## 3.Project Objectives

- Create certificates using different templates.
- Generate certificates for individual participants.
- Generate multiple certificates using CSV files.
- Preview certificates before generating them.
- Customize participant names, course names, and dates.
- Organize generated certificates into separate batch folders.

## 4.Features

### Welcome Page and Dashboard

- Simple and user-friendly interface.
- Easy navigation between different sections.

### Single Certificate Generator

- Enter participant name, course or activity, and date.
- Select from four certificate templates.
- View the certificate preview.
- Generate and save the certificate.

### Multiple Certificate Templates

The application includes four designs:

- Elegant
- Art
- Design
- Sport

### Text Customization

- Different font styles for certificate text.
- Custom text colors.
- Separate text positions for each template.

### Bulk Certificate Generator

- Import participant details using a CSV file.
- Enter a batch name.
- Select a certificate template.
- Preview each participant's certificate.
- Navigate using Previous and Next buttons.
- Generate all certificates together.

### Output Management

- Generated certificates are saved as PNG images.
- Bulk certificates are organized into separate batch folders.
- Filenames include participant names, course or competition names, and template names.
- Duplicate filenames are handled automatically to prevent overwriting.

## 5.Technologies Used

| Technology | Purpose |
| --- | --- |
| Python | Main programming language |
| Tkinter | Graphical user interface |
| Pillow (PIL) | Certificate image creation and editing |
| CSV | Importing participant information |
| pathlib | File and folder management |
| re | Filename cleaning and validation |

## 6.Project Structure

```text
Certificate_Studio/
│
├── assets/
│   ├── templates/
│   │   ├── elegant.png
│   │   ├── art.png
│   │   ├── design.png
│   │   └── sport.png
│   │
│   └── fonts/
│
├── data/
│   ├── participants.csv
│   └── batches/
│
├── output/
│
├── screenshots/
│   ├── welcome.png
│   ├── dashboard.png
│   ├── single_certificate.png
│   ├── bulk_import.png
│   └── bulk_preview.png
│
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── gui.py
│   ├── certificate.py
│   ├── preview.py
│   ├── bulk_csv.py
│   ├── bulk_generator.py
│   └── bulk_preview.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

## 7.Application Screenshots

### Welcome Page

![Welcome Page](Screenshots/welcome_page.png)

### Dashboard

![Dashboard](Screenshots/Dashboard.png)

### Single-Certificate Generator

![Single Certificate](Screenshots/single_certificate_template.png)

### Bulk CSV Import

![Bulk CSV Import](Screenshots/csv_bulk_import.png)

### Browse CSV file

![BRowse CSV File](Screenshots/Browse_csv.png)

### Bulk Certificate Preview

![Bulk Certificate Preview](Screenshots/Preview&Generate.png)

## CSV File Format

The CSV file contains participant information.

Example:

```csv
name,course,date
Aarav Patel,Python Programming,07-12-2026
Riya Shah,Web Development,07-12-2026
Rahul Mehta,Data Science,07-12-2026
```

The CSV file is imported through the Bulk Certificate Generator.

## 8.Installation and Setup

### Clone the Repository

```bash
git clone https://github.com/Aamena164/Python-Intership-BB7-2026.git
```

### Open the Project Folder

```bash
cd Certificate_Studio
```

### Create a Virtual Environment

```bash
python -m venv .venv
```

### Activate the Virtual Environment

For Windows:

```bash
.venv\Scripts\activate
```

### Install Required Libraries

```bash
pip install -r requirements.txt
```

### Run the Application

```bash
python -m src.main
```

## 9.How to Use

### Generate a Single Certificate

- Open Certificate Studio.
- Select the Single Certificate Generator.
- Enter the participant's details.
- Choose a certificate template.
- Preview the certificate.
- Click Generate to save it.

### Generate Bulk Certificates

- Open the Bulk Certificate Generator.
- Enter a batch name.
- Select a certificate template.
- Import a CSV file containing participant details.
- Preview the certificates using Previous and Next.
- Click Generate All to create all certificates.
- Find the generated certificates inside the output folder.

## 10.Output

Generated certificates are saved in PNG format.

For bulk generation, certificates are stored in separate folders according to the batch name.

Example:

```text
output/
│
├── Python_Batch/
│   ├── Aarav_Patel_Python_Programming_elegant_certificate.png
│   └── Riya_Shah_Web_Development_elegant_certificate.png
│
└── Design_Batch/
    └── Rahul_Mehta_Graphic_Design_art_certificate.png
```

## 11.Application Workflow

```mermaid
flowchart TD
    A[Start Certificate Studio] --> B[Dashboard]
    B --> C[Single Certificate]
    B --> D[Bulk Certificate Generator]

    C --> E[Enter Participant Details]
    E --> F[Select Template]
    F --> G[Preview Certificate]
    G --> H[Generate Certificate]

    D --> I[Enter Batch Name]
    I --> J[Import CSV File]
    J --> K[Select Template]
    K --> L[Preview Participants]
    L --> M[Generate All Certificates]

    H --> N[Save PNG Certificate]
    M --> N
```

## 12.Future Improvements

- Add more certificate templates.
- Allow users to customize font sizes and text positions through the interface.
- Add more export formats.
- Add additional design and customization options.

## 13.Conclusion

Certificate Studio is a desktop application developed using Python, Tkinter, and Pillow. It provides an easy way to create individual and bulk certificates with different designs and text styles. The project helped develop practical knowledge of Python programming, GUI development, image processing, CSV handling, and file management.
