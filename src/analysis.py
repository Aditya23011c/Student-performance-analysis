"""
analysis.py - Statistical Analysis and Insight Extraction
Student Performance Analysis System
"""

import pandas as pd
import numpy as np


# ─────────────────────────────────────────────
# 1. BASIC STATISTICS
# ─────────────────────────────────────────────
def basic_statistics(df: pd.DataFrame) -> None:
    """Print descriptive statistics for key numeric columns."""
    print("=" * 55)
    print("  BASIC STATISTICS")
    print("=" * 55)

    cols = ["StudyHours", "Attendance", "Marks"]
    stats = df[cols].describe().T[["mean", "std", "min", "50%", "max"]]
    stats.columns = ["Mean", "Std Dev", "Min", "Median", "Max"]
    stats = stats.round(2)
    print(stats.to_string())
    print()

    # Pass / Fail quick count
    pass_count = (df["Marks"] >= 40).sum()
    fail_count = len(df) - pass_count
    pass_pct   = pass_count / len(df) * 100
    print(f"  Pass (≥40): {pass_count} students ({pass_pct:.1f}%)")
    print(f"  Fail (<40): {fail_count} students ({100 - pass_pct:.1f}%)\n")


# ─────────────────────────────────────────────
# 2. TOP STUDENTS
# ─────────────────────────────────────────────
def top_students(df: pd.DataFrame, n: int = 10) -> pd.DataFrame:
    """Return the top-n students ranked by Marks."""
    print("=" * 55)
    print(f"  TOP {n} STUDENTS (by Marks)")
    print("=" * 55)

    top = (
        df[["Name", "Department", "Marks", "Attendance", "StudyHours"]]
        .sort_values("Marks", ascending=False)
        .head(n)
        .reset_index(drop=True)
    )
    top.index += 1          # 1-based rank
    top.index.name = "Rank"
    print(top.to_string())
    print()
    return top


# ─────────────────────────────────────────────
# 3. LOW PERFORMERS
# ─────────────────────────────────────────────
def low_performers(df: pd.DataFrame, threshold: float = 40.0) -> pd.DataFrame:
    """Identify students scoring below the given threshold."""
    print("=" * 55)
    print(f"  LOW PERFORMERS  (Marks < {threshold})")
    print("=" * 55)

    low = (
        df[df["Marks"] < threshold][
            ["Name", "Department", "Marks", "Attendance", "StudyHours", "AttendanceStatus"]
        ]
        .sort_values("Marks")
        .reset_index(drop=True)
    )
    low.index += 1
    low.index.name = "#"

    if low.empty:
        print("  No students found below the threshold.\n")
    else:
        print(f"  {len(low)} student(s) at risk:\n")
        print(low.to_string())
        print()
    return low


# ─────────────────────────────────────────────
# 4. GROUP ANALYSIS
# ─────────────────────────────────────────────
def group_analysis(df: pd.DataFrame) -> None:
    """Analyse performance across departments, gender, and attendance status."""
    print("=" * 55)
    print("  GROUP ANALYSIS")
    print("=" * 55)

    # By Department
    print("\n  ── By Department ──")
    dept = (
        df.groupby("Department")[["Marks", "Attendance", "StudyHours"]]
        .mean()
        .round(2)
        .sort_values("Marks", ascending=False)
    )
    print(dept.to_string())

    # By Gender
    print("\n  ── By Gender ──")
    gender = df.groupby("Gender")[["Marks", "Attendance", "StudyHours"]].mean().round(2)
    print(gender.to_string())

    # By AttendanceStatus
    print("\n  ── By Attendance Status ──")
    att = df.groupby("AttendanceStatus")[["Marks", "StudyHours"]].mean().round(2)
    print(att.to_string())

    # By PerformanceCategory
    print("\n  ── Performance Category Distribution ──")
    perf = df["PerformanceCategory"].value_counts().sort_index()
    for cat, cnt in perf.items():
        pct = cnt / len(df) * 100
        bar = "█" * int(pct / 2)
        print(f"  {str(cat):<12} {cnt:>4} students  {bar} {pct:.1f}%")
    print()


# ─────────────────────────────────────────────
# 5. INSIGHTS EXTRACTION
# ─────────────────────────────────────────────
def extract_insights(df: pd.DataFrame) -> None:
    """Derive and print at least 5 data-backed insights."""
    print("=" * 55)
    print("  KEY INSIGHTS")
    print("=" * 55)

    # Insight 1 – Attendance vs Marks
    corr_att_marks = df["Attendance"].corr(df["Marks"])
    print(f"\n  1. Attendance ↔ Marks Correlation: {corr_att_marks:.3f}")
    if corr_att_marks > 0.4:
        print("     → Strong positive correlation: higher attendance → higher marks.")
    else:
        print("     → Weak correlation between attendance and marks.")

    # Insight 2 – Study Hours vs Marks
    corr_study_marks = df["StudyHours"].corr(df["Marks"])
    print(f"\n  2. Study Hours ↔ Marks Correlation: {corr_study_marks:.3f}")
    print(f"     → Each additional study hour adds ~{corr_study_marks * df['Marks'].std() / df['StudyHours'].std():.1f} marks on average.")

    # Insight 3 – Regular vs Irregular attenders
    reg   = df[df["AttendanceStatus"] == "Regular"]["Marks"].mean()
    irreg = df[df["AttendanceStatus"] == "Irregular"]["Marks"].mean()
    diff  = reg - irreg
    print(f"\n  3. Regular attenders score {diff:+.1f} marks MORE than irregular attenders on average.")
    print(f"     Regular avg: {reg:.1f}  |  Irregular avg: {irreg:.1f}")

    # Insight 4 – Failure pattern
    fail_df       = df[df["Marks"] < 40]
    fail_irreg_pct = (fail_df["AttendanceStatus"] == "Irregular").mean() * 100
    print(f"\n  4. Among failing students, {fail_irreg_pct:.1f}% have irregular attendance.")
    print("     → Irregular attendance is a strong predictor of failure risk.")

    # Insight 5 – Top department
    best_dept = df.groupby("Department")["Marks"].mean().idxmax()
    best_avg  = df.groupby("Department")["Marks"].mean().max()
    print(f"\n  5. Best-performing department: {best_dept} (avg marks: {best_avg:.1f})")

    # Insight 6 – High study hours bonus
    high_study = df[df["StudyBand"] == "High (>6h)"]["Marks"].mean()
    low_study  = df[df["StudyBand"] == "Low (<3h)"]["Marks"].mean()
    print(f"\n  6. Students studying >6h/day score {high_study - low_study:+.1f} marks more")
    print(f"     than those studying <3h/day ({high_study:.1f} vs {low_study:.1f}).")

    # Insight 7 – Study hours alone is insufficient
    high_study_fail = df[(df["StudyBand"] == "High (>6h)") & (df["Marks"] < 40)]
    print(f"\n  7. {len(high_study_fail)} student(s) study >6h/day yet still score below 40.")
    print("     → Study hours alone do not guarantee success; attendance matters too.\n")
