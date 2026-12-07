# Bulk Certificate Generator

## 1. Student and Project

- **Student:** Aamenaben Altafbhai Vohra
- **SPU ID:** 2024008415
- **Project Type:** Python Automation
- **Internship:** Python Development Internship
- **Project Name:** Bulk Certificate Generator
- **Domain:** Python Programming

## 2. Project Purpose

The program reads people and certificate details from an Excel workbook, places each person's information on a certificate template, and saves one personalized certificate per valid row. It validates the workbook before generating files and reports rows that could not be completed.

## 3. Project Overview

The **Bulk Certificate Generator** is a Python-based desktop application developed using Tkinter. It automates the process of generating multiple student internship certificates using student information stored in an Excel file and a predefined Word certificate template.

The application validates student details, generates certificates in DOCX format, provides a preview before bulk generation, and maintains a history of generated certificates.

## 4. Research

During the research and planning phase, the following areas were studied:

- Studied Python libraries used for automating document generation.
- Researched how to read and process student records from Excel files.
- Explored the `python-docx` library for replacing placeholders in Word templates.
- Studied data validation techniques to identify missing and invalid student information.
- Researched duplicate detection and certificate history management.
- Explored Tkinter for developing a user-friendly desktop interface.
- Studied CSV report generation to track successful, updated, skipped, and failed records.

## 5. Features

- Select an Excel file containing student information.
- Select a predefined Word certificate template.
- Enter the certificate issue date.
- Preview a certificate before generating the complete batch.
- Automatically replace placeholders with student details.
- Validate missing information and invalid internship dates.
- Generate multiple certificates in DOCX format.
- Detect duplicate and updated student records.
- Maintain certificate generation history.
- Generate CSV reports containing processing results.
- Display generation progress through a progress bar.
- Open the output folder directly from the application.

## 6. Technologies Used

- **Programming Language:** Python
- **GUI:** Tkinter
- **Excel Processing:** Pandas, OpenPyXL
- **Word Document Generation:** python-docx
- **Report Generation:** CSV
- **Development Environment:** Visual Studio Code
- **Version Control:** Git and GitHub

## 7. Libraries Used

| Library | Purpose |
| --- | --- |
| pandas | Reading and processing Excel data |
| openpyxl | Excel file support |
| python-docx | Creating and editing Word certificates |
| tkinter | Developing the desktop GUI |
| csv | Generating processing reports |
| json | Storing certificate history |
| hashlib | Creating record signatures |
| pathlib | Managing file paths |
| datetime | Date formatting and validation |
| re | Cleaning certificate filenames |

## 8. Project Structure

```text
Bulk_Certificate_Generator/
│
├── input/
│   └── sample_data.xlsx
│
├── output/
│   ├── certificates/
│   ├── preview/
│   └── reports/
│
├── templates/
│   └── template1.docx
│
├── Screenshots/
│   ├── Word_template.png
│   ├── Certificate_Preview.png
│   ├── Select_excel_Data.png
│   └── Issue_Date_Generate_inBulk.png
│
├── src/
│   ├── main.py
│   ├── gui.py
│   ├── processor.py
│   ├── config.py
│   └── history_manager.py
│
├── tests/
│   ├── test_processor.py
│   └── test_generator.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

## 9. Installation

Clone the repository:

```bash
git clone https://github.com/Aamena164/Python-Intership-BB7-2026.git
```

Navigate to the project folder:

```bash
cd Python-Intership-BB7-2026/Project-Internship/Bulk-Certificate-generator
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment on Windows:

```bash
.venv\Scripts\activate
```

Install the required libraries:

```bash
pip install -r requirements.txt
```

## 10. Excel File Format

The Excel file must contain the following columns:

| Column Name | Description |
| --- | --- |
| Student_Name | Student's full name |
| Father_Name | Father's name |
| Grade | Student's grade or course |
| Starting_Date | Internship starting date |
| Ending_Date | Internship ending date |

Dates should be entered in a valid date format.

## 11. How to Run

Run the following command from the project folder:

```bash
python src/gui.py
```

## 12. Application Workflow

1. Select the Excel file containing student information.
2. Select the Word certificate template.
3. Enter the certificate issue date in DD/MM/YYYY format.
4. Click **Preview Certificate** to check the certificate.
5. Click **Generate Certificates** to process all student records.
6. Generated certificates are saved in the certificates folder.
7. Processing reports are saved in the reports folder.

## 13. Screenshots

The following screenshots demonstrate the main features and workflow of the Bulk Certificate Generator application.

### 1. Word Certificate Template

This screenshot shows the Word certificate template used for generating personalized certificates.

![Word Certificate Template](Screenshots/Word_template.png)

### 2. Certificate Preview

This screenshot shows the certificate preview before generating certificates in bulk.

![Certificate Preview](Screenshots/Certificate_Preview.png)

### 3. Select Excel Data

This screenshot shows the Excel file selection process used to import student information.

![Select Excel Data](Screenshots/Select_excel_Data.png)

### 4. Issue Date and Bulk Generation

This screenshot shows the issue date selection and the bulk certificate generation process through the application.

![Issue Date and Generate in Bulk](Screenshots/Issue_Date%20_Generate_InBulk.png)

## 14. Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[Open Tkinter Application]
    B --> C[Select Excel File]
    C --> D[Select Word Template]
    D --> E[Enter Issued Date]
    E --> F[Preview Certificate]
    F --> G{Preview Correct?}
    G -->|No| D
    G -->|Yes| H[Generate Certificates]
    H --> I[Read Excel Records]
    I --> J[Validate Student Data]
    J --> K{Data Valid?}
    K -->|No| L[Record Validation Error]
    K -->|Yes| M[Check Certificate History]
    M --> N{Record Already Exists?}
    N -->|Yes| O{Details Changed?}
    O -->|No| P[Skip Record]
    O -->|Yes| Q[Update Certificate]
    N -->|No| R[Generate New Certificate]
    L --> S[Process Next Student]
    P --> S
    Q --> S
    R --> S
    S --> T{More Records?}
    T -->|Yes| I
    T -->|No| U[Generate CSV Report]
    U --> V[Save Certificate History]
    V --> W([End])
```

## 15. Output

The application generates:

- Individual student certificates in DOCX format.
- A certificate preview in the preview folder.
- CSV reports containing generation status and error details.
- JSON history records for tracking previously generated certificates.

## 16. Validation and Testing

The application checks:

- Missing student names and father's names.
- Missing grades.
- Missing internship dates.
- Invalid date formats.
- Starting dates later than ending dates.
- Duplicate student records.
- Updated student information.

## 17. Future Enhancements

- Export certificates to PDF format.
- Add more certificate templates.
- Improve the graphical user interface.
- Add advanced certificate customization options.

## 18. Conclusion

The **Bulk Certificate Generator** reduces manual work and saves time by automating the process of creating multiple student internship certificates.It provides data validation, certificate preview, history tracking, and processing reports through a simple desktop application.
