# Name        : Aishwary Tiwari
# Roll Number : Your Roll No
# Unit        : 4 - File Handling & Introduction to NumPy
# Question No : 4.2 - Structured Data ETL Pipeline (CSV -> JSON & XML & HTML)
#
# Concepts    : csv, json, xml.etree.ElementTree and HTML file handling
"""Extract : create students.csv and read it back with csv.DictReader
   Transform: clean text, compute summary statistics, filter by a threshold
   Load     : export the filtered records as JSON, XML and a styled HTML table
"""

import csv
import html
import json
import os
import xml.etree.ElementTree as ET

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE_DIR, "students.csv")
JSON_FILE = os.path.join(BASE_DIR, "students_filtered.json")
XML_FILE = os.path.join(BASE_DIR, "students_filtered.xml")
HTML_FILE = os.path.join(BASE_DIR, "students_report.html")

THRESHOLD = 60            # keep students scoring at least this much

# Raw data - deliberately a little messy (extra spaces / inconsistent case)
RAW_ROWS = [
    ("ID", "Name", "Branch", "Score", "Status"),
    (101, "  aarav sharma", "CSE", 88, "Active"),
    (102, "Diya Patel ", "cse", 74, "Active"),
    (103, "rohan mehta", "ECE", 55, "Active"),
    (104, "Sneha Iyer", "ECE", 91, "Active"),
    (105, " Karan Singh", "Mechanical", 48, "Inactive"),
    (106, "Meera Nair", "Mechanical", 67, "Active"),
    (107, "Vikram Rao", "Civil", 59, "Active"),
    (108, "ananya das", "Civil", 82, "Active"),
    (109, "Ishaan Gupta", "CSE", 63, "Inactive"),
    (110, "Pooja Reddy ", "ece", 77, "Active"),
    (111, "Aditya Joshi", "Mechanical", 71, "Active"),
    (112, "Kavya Menon", "Civil", 45, "Active"),
]


# --------------------------------------------------------------------------
# EXTRACT
# --------------------------------------------------------------------------
def create_csv(path):
    with open(path, "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows(RAW_ROWS)


def read_csv(path):
    with open(path, "r", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


# --------------------------------------------------------------------------
# TRANSFORM
# --------------------------------------------------------------------------
def clean_branch(text):
    """Short codes (CSE, ECE) -> UPPER CASE; longer names -> Title Case."""
    text = text.strip()
    return text.upper() if len(text) <= 3 else text.title()


def clean_records(rows):
    cleaned = []
    for row in rows:
        cleaned.append({
            "ID": int(row["ID"]),                       # str -> int
            "Name": row["Name"].strip().title(),
            "Branch": clean_branch(row["Branch"]),
            "Score": float(row["Score"]),               # str -> float
            "Status": row["Status"].strip().title(),
        })
    return cleaned


def summarise(records):
    scores = [r["Score"] for r in records]
    overall = {"count": len(scores), "mean": round(sum(scores) / len(scores), 2),
               "min": min(scores), "max": max(scores)}

    groups = {}
    for r in records:
        groups.setdefault(r["Branch"], []).append(r["Score"])
    per_branch = {}
    for branch, values in sorted(groups.items()):
        per_branch[branch] = {"count": len(values),
                              "mean": round(sum(values) / len(values), 2),
                              "min": min(values), "max": max(values)}
    return overall, per_branch


def filter_records(records, threshold):
    return [r for r in records if r["Score"] >= threshold]


# --------------------------------------------------------------------------
# LOAD
# --------------------------------------------------------------------------
def export_json(path, records, overall, per_branch):
    payload = {
        "threshold": THRESHOLD,
        "summary_all_students": overall,
        "summary_by_branch": per_branch,
        "filtered_records": records,
    }
    with open(path, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=4)


def export_xml(path, records, per_branch):
    root = ET.Element("students", attrib={"threshold": str(THRESHOLD),
                                          "count": str(len(records))})
    for r in records:
        student = ET.SubElement(root, "student", attrib={"id": str(r["ID"])})
        ET.SubElement(student, "name").text = r["Name"]
        ET.SubElement(student, "branch").text = r["Branch"]
        ET.SubElement(student, "score").text = f"{r['Score']:.1f}"
        ET.SubElement(student, "status").text = r["Status"]

    summary = ET.SubElement(root, "branch_summary")
    for branch, s in per_branch.items():
        ET.SubElement(summary, "branch", attrib={
            "name": branch, "count": str(s["count"]), "mean": str(s["mean"]),
            "min": str(s["min"]), "max": str(s["max"])})

    tree = ET.ElementTree(root)
    ET.indent(tree, space="    ")                       # pretty-print (Python 3.9+)
    tree.write(path, encoding="utf-8", xml_declaration=True)


def export_html(path, records, overall, per_branch):
    rows = ""
    for r in records:
        badge = "active" if r["Status"] == "Active" else "inactive"
        rows += (f"      <tr><td>{r['ID']}</td><td>{html.escape(r['Name'])}</td>"
                 f"<td>{html.escape(r['Branch'])}</td><td>{r['Score']:.1f}</td>"
                 f"<td><span class='{badge}'>{r['Status']}</span></td></tr>\n")

    summary_rows = ""
    for branch, s in per_branch.items():
        summary_rows += (f"      <tr><td>{html.escape(branch)}</td><td>{s['count']}</td>"
                         f"<td>{s['mean']}</td><td>{s['min']}</td><td>{s['max']}</td></tr>\n")

    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Student Score Report</title>
  <style>
    body   {{ font-family: Segoe UI, Arial, sans-serif; margin: 30px; background: #f4f6f8; color: #222; }}
    h1     {{ color: #1f4e79; }}
    table  {{ border-collapse: collapse; width: 100%; max-width: 760px; margin-bottom: 30px;
              background: #fff; box-shadow: 0 2px 6px rgba(0,0,0,.12); }}
    th     {{ background: #1f4e79; color: #fff; padding: 10px; text-align: left; }}
    td     {{ padding: 9px 10px; border-bottom: 1px solid #e0e0e0; }}
    tr:nth-child(even) td {{ background: #f0f5fa; }}
    .active   {{ color: #1b7a3d; font-weight: bold; }}
    .inactive {{ color: #b3261e; font-weight: bold; }}
    .note  {{ color: #555; }}
  </style>
</head>
<body>
  <h1>Student Score Report</h1>
  <p class="note">Students scoring &ge; {THRESHOLD} &mdash; {len(records)} of {overall['count']} records
     (class mean {overall['mean']}, min {overall['min']}, max {overall['max']}).</p>

  <h2>Filtered Records</h2>
  <table>
    <thead><tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr></thead>
    <tbody>
{rows}    </tbody>
  </table>

  <h2>Summary by Branch (all students)</h2>
  <table>
    <thead><tr><th>Branch</th><th>Count</th><th>Mean</th><th>Min</th><th>Max</th></tr></thead>
    <tbody>
{summary_rows}    </tbody>
  </table>
</body>
</html>
"""
    with open(path, "w", encoding="utf-8") as f:
        f.write(page)


# --------------------------------------------------------------------------
def main():
    create_csv(CSV_FILE)
    print(f"[Extract]   Created {os.path.basename(CSV_FILE)} with {len(RAW_ROWS) - 1} records.")

    records = clean_records(read_csv(CSV_FILE))
    print(f"[Transform] Cleaned {len(records)} records (trimmed spaces, fixed case, cast types).")

    overall, per_branch = summarise(records)
    print("\n  Overall  : count={count}  mean={mean}  min={min}  max={max}".format(**overall))
    print(f"  {'Branch':<12}{'Count':>6}{'Mean':>8}{'Min':>7}{'Max':>7}")
    for branch, s in per_branch.items():
        print(f"  {branch:<12}{s['count']:>6}{s['mean']:>8}{s['min']:>7}{s['max']:>7}")

    filtered = filter_records(records, THRESHOLD)
    print(f"\n[Transform] {len(filtered)} of {len(records)} records have Score >= {THRESHOLD}.")

    export_json(JSON_FILE, filtered, overall, per_branch)
    export_xml(XML_FILE, filtered, per_branch)
    export_html(HTML_FILE, filtered, overall, per_branch)
    print("[Load]      Exported:")
    for path in (JSON_FILE, XML_FILE, HTML_FILE):
        print(f"            - {os.path.basename(path)}")

    # quick verification: read the JSON and XML back
    with open(JSON_FILE, "r", encoding="utf-8") as f:
        json_count = len(json.load(f)["filtered_records"])
    xml_count = len(ET.parse(XML_FILE).getroot().findall("student"))
    print(f"\n[Verify]    JSON records = {json_count}, XML <student> nodes = {xml_count}")


if __name__ == "__main__":
    main()
