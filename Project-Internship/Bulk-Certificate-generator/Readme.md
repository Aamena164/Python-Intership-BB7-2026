# Bulk Certificate Generator

## Student Details

- **Student Name:** Aamenaben Altafbhai Vohra
- **Internship:** Python Development Internship
- **Organization:** Gradmy
- **Project Name:** Bulk Certificate Generator
- **Project Type:** Python Automation
- **Domain:** Python Programming

---

## 1. Project Overview

The **Bulk Certificate Generator** is a Python-based automation project developed during my Python Developer Internship at Gradmy.

The project automates the process of generating multiple personalized certificates using student information stored in an Excel workbook and a Microsoft Word certificate template.

Instead of manually preparing certificates for every student, the application reads student details, validates the information, inserts the details into the Word template, and generates individual certificates automatically.

The project includes a Tkinter graphical user interface (GUI) to make the process simple and user-friendly.

## 2. Project Objectives

- Automate bulk certificate generation.
- Read student information from Excel.
- Use a Word document as a certificate template.
- Reduce manual work and save time.
- Validate student information before generation.
- Preview certificates before generating the complete batch.
- Prevent duplicate output files.
- Generate a batch report showing successful and failed records.

## 3. Main Features

1. **Excel File Selection:** Select an Excel workbook containing student details.
2. **Word Template Selection:** Choose the certificate template.
3. **Certificate Preview:** Preview a certificate before generating all certificates.
4. **Data Validation:** Check required student information and identify missing fields.
5. **Automatic Generation:** Generate individual Word certificates for valid student records.
6. **Issue Date:** Enter the certificate issue date through the GUI.
7. **Duplicate Prevention:** Avoid overwriting previously generated certificates.
8. **Batch Report:** Generate a report containing student names, certificate status, output details, and errors.
9. **User-Friendly GUI:** Use a three-step interface built with Tkinter.

## 4. Project Screenshots

### 1. Word Template Selection

Shows the Word certificate template used for generating certificates.

![Word Template](Screenshots/Word_template.png)

### 2. Certificate Preview

Shows the preview of the generated certificate before bulk generation.

![Certificate Preview](Screenshots/Certificate_Preview.png)

### 3. Excel File Selection

Shows the Excel student data selection screen.

![Select Excel Data](Screenshots\Excel_Data.png)

### 4. Issue Date and Certificate Generation

Shows the issue date and certificate generation interface.

![Issue Date and Generate Certificates](Screenshots\Issue_Date_Generate_InBulk.png)

## 5. Technologies Used

| Technology | Purpose |
| --- | --- |
| Python | Main programming language |
| Tkinter | Graphical user interface |
| Pandas | Reading and processing Excel data |
| OpenPyXL | Excel workbook support |
| Python-docx | Reading and modifying Word templates |
| Pytest | Testing and validation |
| Git | Version control |
| GitHub | Project repository |
| VS Code | Development environment |

## 6. Project Structure

```text
Bulk-Certificate-Generator/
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
├── docs/
│   └── certificate_template.docx
│
├── Screenshots/
│   ├── Certificate_Preview.png
│   ├── Issue_Date_Generate_Input_Bulk.png
│   ├── Select_Excel_Data.png
│   └── Word_template.png
├── input/
│   └── sample_data.xlsx
│
├── output/
│   ├── certificate/
│   ├── preview/
│   └── report/
│
├── requirements.txt
├── README.md
└── .gitignore
```

## 7. Project Workflow

1. Open the application.
2. Select the Word certificate template.
3. Select the Excel workbook.
4. Preview the certificate.
5. Enter the issue date.
6. Select the output folder.
7. Generate certificates.
8. View the generated certificates and batch report.

## 8. Data Validation

The application checks student information before generating certificates.

Validation includes:

- Missing student names.
- Missing ID numbers.
- Missing grades.
- Missing starting dates.
- Missing ending dates.
- Invalid student records.
- Duplicate certificate prevention.

Invalid records are reported instead of being processed as successful certificates.

## 9. Testing

The project includes automated tests using Pytest.

Testing covers:

- Excel data processing.
- Required field validation.
- Certificate generation.
- Missing information.
- Duplicate prevention.

## 10. Expected Output

The application generates:

- Individual personalized Word certificates.
- Certificate previews.
- Batch generation reports.
- Status information for successful and failed records.

## 11. Conclusion

The Bulk Certificate Generator helped me apply my Python programming knowledge to a practical automation project.

Through this project, I gained experience in Python, Excel processing, Word document automation, Tkinter GUI development, testing, Git, and GitHub.

This project demonstrates how Python automation can reduce repetitive manual work and make certificate generation faster and more efficient.

---

**Developed by:** Aamenaben Altafbhai Vohra  
**Internship:** Python Developer Intern at Gradmy  
**Project:** Bulk Certificate Generator
