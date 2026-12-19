# Name        : Aishwary Tiwari
# Roll Number : Your Roll No
# Unit        : 4 - File Handling & Introduction to NumPy
# Question No : 4.1 - Multi-File Log Analyzer & Report Generator
#
# Concepts    : text file modes (r / w / a), file objects, context managers (with)
"""1. Generate server.log (write mode)
   2. Parse it (read mode) -> lines, words, characters, severity counts, top-5 words
   3. Write report.txt (write mode)
   4. Append an execution timestamp to audit.txt (append mode)
All files are created next to this script, whichever folder you run it from.
"""

import os
import random
import string
from collections import Counter
from datetime import datetime, timedelta

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOG_FILE = os.path.join(BASE_DIR, "server.log")
REPORT_FILE = os.path.join(BASE_DIR, "report.txt")
AUDIT_FILE = os.path.join(BASE_DIR, "audit.txt")

SEVERITIES = ("INFO", "WARNING", "ERROR")

MESSAGES = {
    "INFO": ["User login successful", "Server started on port 8080",
             "Request processed successfully", "Cache refreshed successfully",
             "Backup completed successfully", "Scheduled job completed"],
    "WARNING": ["High memory usage detected", "Slow response from database",
                "Disk space running low", "Retrying failed request"],
    "ERROR": ["Database connection failed", "Request timeout while processing",
              "Disk write failed", "Service unavailable"],
}


# --------------------------------------------------------------------------
# Step 1 - generate a sample log file  (mode "w")
# --------------------------------------------------------------------------
def generate_log(path, line_count=30):
    random.seed(42)                                 # same log every run
    moment = datetime(2025, 1, 15, 9, 0, 0)
    with open(path, "w", encoding="utf-8") as log:
        for _ in range(line_count):
            moment += timedelta(seconds=random.randint(5, 240))
            level = random.choices(SEVERITIES, weights=[60, 25, 15])[0]
            message = random.choice(MESSAGES[level])
            log.write(f"{moment:%Y-%m-%d %H:%M:%S} [{level}] {message}\n")
    return line_count


# --------------------------------------------------------------------------
# Step 2 - parse the log file  (mode "r")
# --------------------------------------------------------------------------
def analyse_log(path):
    total_lines = total_words = total_chars = 0
    severity_count = {level: 0 for level in SEVERITIES}
    word_counter = Counter()
    first_time = last_time = None

    with open(path, "r", encoding="utf-8") as log:
        for line in log:
            total_lines += 1
            total_words += len(line.split())
            total_chars += len(line)               # includes the newline character

            timestamp = line[:19]                  # 'YYYY-MM-DD HH:MM:SS'
            first_time = first_time or timestamp
            last_time = timestamp

            for level in SEVERITIES:
                if f"[{level}]" in line:
                    severity_count[level] += 1

            message = line.split("]", 1)[1].strip()          # text after the [LEVEL]
            for word in message.lower().split():
                word = word.strip(string.punctuation)
                if word:
                    word_counter[word] += 1

    return {
        "lines": total_lines, "words": total_words, "chars": total_chars,
        "severity": severity_count, "top_words": word_counter.most_common(5),
        "first": first_time, "last": last_time,
    }


# --------------------------------------------------------------------------
# Step 3 - write the formatted report  (mode "w")
# --------------------------------------------------------------------------
def write_report(path, stats):
    with open(path, "w", encoding="utf-8") as report:
        report.write("=" * 50 + "\n")
        report.write("          SERVER LOG ANALYSIS REPORT\n")
        report.write("=" * 50 + "\n")
        report.write(f"Source file      : {os.path.basename(LOG_FILE)}\n")
        report.write(f"Log period       : {stats['first']}  ->  {stats['last']}\n\n")
        report.write("FILE STATISTICS\n")
        report.write("-" * 50 + "\n")
        report.write(f"  Total lines      : {stats['lines']}\n")
        report.write(f"  Total words      : {stats['words']}\n")
        report.write(f"  Total characters : {stats['chars']}\n\n")
        report.write("SEVERITY BREAKDOWN\n")
        report.write("-" * 50 + "\n")
        for level, count in stats["severity"].items():
            percent = count / stats["lines"] * 100
            report.write(f"  {level:<9}: {count:>3}  ({percent:5.1f}%)\n")
        report.write("\nTOP 5 MOST FREQUENT WORDS (message text)\n")
        report.write("-" * 50 + "\n")
        for rank, (word, count) in enumerate(stats["top_words"], start=1):
            report.write(f"  {rank}. {word:<15} {count:>3} times\n")
        report.write("=" * 50 + "\n")


# --------------------------------------------------------------------------
# Step 4 - append an audit entry  (mode "a")
# --------------------------------------------------------------------------
def append_audit(path, stats):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(path, "a", encoding="utf-8") as audit:
        audit.write(f"[{now}] Log analysis executed | lines={stats['lines']} | "
                    f"errors={stats['severity']['ERROR']} | report=report.txt\n")


def main():
    count = generate_log(LOG_FILE)
    print(f"[1] Generated {os.path.basename(LOG_FILE)} with {count} lines (mode 'w').")

    stats = analyse_log(LOG_FILE)
    print(f"[2] Parsed log file (mode 'r'): {stats['lines']} lines, "
          f"{stats['words']} words, {stats['chars']} characters.")

    write_report(REPORT_FILE, stats)
    print(f"[3] Wrote {os.path.basename(REPORT_FILE)} (mode 'w').")

    append_audit(AUDIT_FILE, stats)
    print(f"[4] Appended execution timestamp to {os.path.basename(AUDIT_FILE)} (mode 'a').")

    print("\n----- first 5 lines of server.log -----")
    with open(LOG_FILE, "r", encoding="utf-8") as log:
        for _ in range(5):
            print(log.readline(), end="")

    print("\n----- report.txt -----")
    with open(REPORT_FILE, "r", encoding="utf-8") as report:
        print(report.read())

    print("----- audit.txt (all runs so far) -----")
    with open(AUDIT_FILE, "r", encoding="utf-8") as audit:
        print(audit.read())


if __name__ == "__main__":
    main()
