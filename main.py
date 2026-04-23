"""
main.py - Entry Point
Student Performance Analysis System
"""

import os
import sys

# Allow imports from src/
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

from preprocess import load_dataset, handle_missing_values, remove_outliers, feature_engineering
from analysis   import basic_statistics, top_students, low_performers, group_analysis, extract_insights

DATASET_PATH = os.path.join(os.path.dirname(__file__), "data", "student_dataset.csv")

BANNER = """
╔══════════════════════════════════════════════════╗
║      STUDENT PERFORMANCE ANALYSIS SYSTEM         ║
║      Aditya Prakash Gupta  |  MPEC, Kanpur       ║
╚══════════════════════════════════════════════════╝
"""


def main():
    print(BANNER)

    # ── STEP 1: Load ─────────────────────────────
    print("━" * 55)
    print("  STEP 1 │ DATA LOADING")
    print("━" * 55)
    df = load_dataset(DATASET_PATH)

    # ── STEP 2: Clean ────────────────────────────
    print("━" * 55)
    print("  STEP 2 │ DATA CLEANING")
    print("━" * 55)
    df = handle_missing_values(df)
    df = remove_outliers(df)

    # ── STEP 3: Feature Engineering ──────────────
    print("━" * 55)
    print("  STEP 3 │ FEATURE ENGINEERING")
    print("━" * 55)
    df = feature_engineering(df)

    # ── STEP 4: Analysis ─────────────────────────
    print("━" * 55)
    print("  STEP 4 │ DATA ANALYSIS")
    print("━" * 55)
    basic_statistics(df)
    top_students(df, n=10)
    low_performers(df)
    group_analysis(df)

    # ── STEP 5: Insights ─────────────────────────
    print("━" * 55)
    print("  STEP 5 │ INSIGHTS EXTRACTION")
    print("━" * 55)
    extract_insights(df)

    print("━" * 55)
    print("  [✔] Analysis complete.")
    print("━" * 55)


if __name__ == "__main__":
    main()
