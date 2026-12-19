# Python-Practical--AishwaryTiwari---RU-25-10121-

# Python Programming Practical Assignment

| | |
|---|---|
| **Name** | Aishwary Tiwari |
| **Roll Number** | RU-25-10121 |

## Questions Attempted (2 per unit)

| Unit | Q No. | Program Title | File(s) |
|------|-------|---------------|---------|
| 1 | 1.1 | Menu-Driven Number Theory & Pattern Suite | `Unit_1/q1_1_number_suite.py` |
| 1 | 1.2 | Text Forensics & Password Policy Auditor | `Unit_1/q1_2_text_forensics.py` |
| 2 | 2.1 | Modular Retail Inventory & Billing System | `Unit_2/q2_1_retail_billing.py`, `Unit_2/billing_utils.py` |
| 2 | 2.2 | Functional Data Pipeline & Recursive Toolkit | `Unit_2/q2_2_functional_toolkit.py` |
| 3 | 3.1 | Multi-Account Banking Application | `Unit_3/q3_1_banking.py` |
| 3 | 3.2 | University Employee & Payroll System | `Unit_3/q3_2_payroll.py` |
| 4 | 4.1 | Multi-File Log Analyzer & Report Generator | `Unit_4/q4_1_log_analyzer.py` |
| 4 | 4.2 | Structured Data ETL Pipeline (CSV -> JSON, XML, HTML) | `Unit_4/q4_2_csv_etl.py` |
| 5 | 5.1 | End-to-End Sales Data Cleaning & Aggregation | `Unit_5/q5_1_sales_cleaning.py` |
| 5 | 5.2 | Multi-Chart Student Performance Report | `Unit_5/q5_2_student_charts.py` |

## Repository Structure

```
Python-Practical-<YourName>-<RollNo>/
├── README.md
├── Unit_1/   q1_1_number_suite.py, q1_2_text_forensics.py
├── Unit_2/   q2_1_retail_billing.py, billing_utils.py (helper module), q2_2_functional_toolkit.py
├── Unit_3/   q3_1_banking.py, q3_2_payroll.py
├── Unit_4/   q4_1_log_analyzer.py, q4_2_csv_etl.py
│             + server.log, report.txt, audit.txt, students.csv,
│               students_filtered.json, students_filtered.xml, students_report.html
└── Unit_5/   q5_1_sales_cleaning.py, q5_2_student_charts.py
              + sales_cleaned.csv, sales_by_region.csv, sales_by_category.csv,
                student_scores.csv, bar_subject_averages.png,
                pie_grade_distribution.png, hist_percentage_distribution.png
```

## How to Run

Python 3.9 or newer is required (Unit 4.2 uses `ET.indent`).

```bash
# Units 1-4 use only the standard library
python Unit_1/q1_1_number_suite.py
python Unit_2/q2_1_retail_billing.py      # keep billing_utils.py in the same folder
python Unit_4/q4_1_log_analyzer.py

# Unit 5 needs third-party packages
pip install pandas numpy matplotlib
python Unit_5/q5_1_sales_cleaning.py
python Unit_5/q5_2_student_charts.py
```

All output files are written next to the script that creates them, no matter which folder the program is launched from.
