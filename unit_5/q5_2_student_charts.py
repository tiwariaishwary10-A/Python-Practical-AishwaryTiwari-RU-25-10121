# Name        : Aishwary Tiwari
# Roll Number : RU-25-10121
# Unit        : 5 - Data Manipulation & Visualization using Pandas & Matplotlib
# Question No : 5.2 - Multi-Chart Student Performance Report
#
# Concepts    : Pandas DataFrame + Matplotlib bar, pie and histogram charts
"""Requires:  pip install pandas numpy matplotlib

Creates a 24-student x 5-subject DataFrame, computes averages / totals / grades and
saves three high-DPI charts (.png) next to this script:
    bar_subject_averages.png, pie_grade_distribution.png, hist_percentage_distribution.png
"""

import os

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SUBJECTS = ["Maths", "Physics", "Chemistry", "English", "Computer Sci"]
GRADE_ORDER = ["A", "B", "C", "D", "F"]
GRADE_COLORS = {"A": "#2e7d32", "B": "#66bb6a", "C": "#fdd835", "D": "#fb8c00", "F": "#e53935"}
DPI = 300

NAMES = ["Aarav", "Aditi", "Ananya", "Arjun", "Bhavya", "Chirag", "Deepika", "Dhruv",
         "Esha", "Farhan", "Gauri", "Harsh", "Ishita", "Jay", "Kavya", "Lakshya",
         "Meera", "Nikhil", "Omkar", "Priya", "Rahul", "Saanvi", "Tanvi", "Vikram"]


# --------------------------------------------------------------------------
# Data preparation (Pandas)
# --------------------------------------------------------------------------
def assign_grade(percentage):
    if percentage >= 80:
        return "A"
    if percentage >= 70:
        return "B"
    if percentage >= 60:
        return "C"
    if percentage >= 50:
        return "D"
    return "F"


def build_dataframe():
    rng = np.random.default_rng(seed=7)                       # reproducible data
    subject_base = np.array([68, 62, 66, 72, 76])             # typical mark per subject
    ability = rng.normal(0, 11, size=(len(NAMES), 1))         # each student's overall level
    noise = rng.normal(0, 7, size=(len(NAMES), len(SUBJECTS)))
    marks = (subject_base + ability + noise).clip(25, 100).round().astype(int)

    df = pd.DataFrame(marks, columns=SUBJECTS)
    df.insert(0, "Student", NAMES)
    df["Total"] = df[SUBJECTS].sum(axis=1)
    df["Percentage"] = (df["Total"] / (len(SUBJECTS) * 100) * 100).round(2)
    df["Grade"] = df["Percentage"].apply(assign_grade)
    return df


# --------------------------------------------------------------------------
# Chart (a) - Bar chart of subject averages
# --------------------------------------------------------------------------
def bar_chart(subject_avg, path):
    fig, ax = plt.subplots(figsize=(9, 5.5))
    colors = plt.cm.viridis(np.linspace(0.15, 0.85, len(subject_avg)))

    for subject, value, color in zip(subject_avg.index, subject_avg.values, colors):
        bar = ax.bar(subject, value, color=color, edgecolor="black", width=0.6, label=subject)
        ax.text(bar[0].get_x() + bar[0].get_width() / 2, value + 1, f"{value:.1f}",
                ha="center", va="bottom", fontsize=11, fontweight="bold")

    overall = subject_avg.mean()
    ax.axhline(overall, color="crimson", linestyle="--", linewidth=1.5,
               label=f"Mean = {overall:.1f}")

    ax.set_title("Average Marks per Subject", fontsize=15, fontweight="bold")
    ax.set_xlabel("Subject", fontsize=12)
    ax.set_ylabel("Average Marks (out of 100)", fontsize=12)
    ax.set_ylim(0, 100)
    ax.set_axisbelow(True)
    ax.grid(axis="y", linestyle=":", alpha=0.7)
    ax.legend(title="Subjects", loc="upper left", bbox_to_anchor=(1.01, 1), frameon=True)
    fig.tight_layout()
    fig.savefig(path, dpi=DPI, bbox_inches="tight")
    return fig


# --------------------------------------------------------------------------
# Chart (b) - Pie chart of grade distribution (largest slice exploded)
# --------------------------------------------------------------------------
def pie_chart(grade_counts, path):
    labels = [g for g in GRADE_ORDER if grade_counts.get(g, 0) > 0]
    sizes = [grade_counts[g] for g in labels]
    colors = [GRADE_COLORS[g] for g in labels]
    top = sizes.index(max(sizes))                             # index of the biggest slice
    explode = [0.12 if i == top else 0 for i in range(len(sizes))]

    fig, ax = plt.subplots(figsize=(7.5, 6.5))
    wedges, texts, autotexts = ax.pie(
        sizes, labels=[f"Grade {g}" for g in labels], colors=colors, explode=explode,
        autopct="%1.1f%%", startangle=90, pctdistance=0.78, labeldistance=1.08,
        wedgeprops={"edgecolor": "white", "linewidth": 1.5})
    for grade, t in zip(labels, autotexts):
        t.set_fontsize(11)
        t.set_fontweight("bold")
        t.set_color("white" if grade in ("A", "F") else "black")   # contrast on dark slices

    ax.legend(wedges, [f"Grade {g}: {c} student(s)" for g, c in zip(labels, sizes)],
              title="Grade distribution", loc="center left", bbox_to_anchor=(1.0, 0.5))
    ax.set_title("Grade Distribution of Students", fontsize=15, fontweight="bold")
    ax.grid(False)
    ax.axis("equal")
    fig.tight_layout()
    fig.savefig(path, dpi=DPI, bbox_inches="tight")
    return fig


# --------------------------------------------------------------------------
# Chart (c) - Histogram of overall percentages
# --------------------------------------------------------------------------
def histogram(percentages, path):
    low = int(np.floor(percentages.min() / 5) * 5)
    high = int(np.ceil(percentages.max() / 5) * 5) + 5
    bins = np.arange(low, high, 5)

    fig, ax = plt.subplots(figsize=(9, 5.5))
    ax.hist(percentages, bins=bins, color="#42a5f5", edgecolor="black", alpha=0.9,
            label=f"Students (n = {len(percentages)})")
    mean_value = percentages.mean()
    ax.axvline(mean_value, color="crimson", linestyle="--", linewidth=2,
               label=f"Mean = {mean_value:.1f}%")
    ax.axvline(percentages.median(), color="darkgreen", linestyle="-.", linewidth=2,
               label=f"Median = {percentages.median():.1f}%")

    ax.set_title("Distribution of Overall Percentages", fontsize=15, fontweight="bold")
    ax.set_xlabel("Overall Percentage (%)", fontsize=12)
    ax.set_ylabel("Number of Students", fontsize=12)
    ax.set_xticks(bins)
    ax.set_yticks(range(0, int(ax.get_ylim()[1]) + 2))
    ax.set_axisbelow(True)
    ax.grid(axis="y", linestyle=":", alpha=0.7)
    ax.legend()
    fig.tight_layout()
    fig.savefig(path, dpi=DPI, bbox_inches="tight")
    return fig


# --------------------------------------------------------------------------
def main():
    df = build_dataframe()
    df.to_csv(os.path.join(BASE_DIR, "student_scores.csv"), index=False)

    print("=" * 78)
    print("STUDENT DATAFRAME (first 8 rows)")
    print("=" * 78)
    print(df.head(8).to_string(index=False))

    subject_avg = df[SUBJECTS].mean().round(2)
    print("\nSubject averages:")
    print(subject_avg.to_string())

    print("\nTop 3 students by total:")
    print(df.nlargest(3, "Total")[["Student", "Total", "Percentage", "Grade"]].to_string(index=False))

    grade_counts = df["Grade"].value_counts()
    print("\nGrade counts:")
    print(grade_counts.reindex(GRADE_ORDER, fill_value=0).to_string())

    bar_path = os.path.join(BASE_DIR, "bar_subject_averages.png")
    pie_path = os.path.join(BASE_DIR, "pie_grade_distribution.png")
    hist_path = os.path.join(BASE_DIR, "hist_percentage_distribution.png")

    bar_chart(subject_avg, bar_path)
    pie_chart(grade_counts, pie_path)
    histogram(df["Percentage"], hist_path)
    print("\nSaved charts (300 DPI):")
    for p in (bar_path, pie_path, hist_path):
        print("  -", os.path.basename(p))

    plt.show()                       # opens the three chart windows on your computer


if __name__ == "__main__":
    main()
