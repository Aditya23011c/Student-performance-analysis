"""
preprocess.py - Data Loading, Cleaning, and Feature Engineering
Student Performance Analysis System
"""

import pandas as pd
import numpy as np


# ─────────────────────────────────────────────
# 1. LOAD DATASET
# ─────────────────────────────────────────────
def load_dataset(filepath: str) -> pd.DataFrame:
    """Load the student dataset from a CSV file."""
    df = pd.read_csv(filepath)
    print(f"[✔] Dataset loaded: {df.shape[0]} rows × {df.shape[1]} columns")
    print(f"    Columns: {list(df.columns)}\n")
    return df


# ─────────────────────────────────────────────
# 2. HANDLE MISSING VALUES
# ─────────────────────────────────────────────
def handle_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    """Fill missing numeric values with column medians."""
    missing_before = df.isnull().sum().sum()
    print(f"[i] Missing values before cleaning: {missing_before}")

    numeric_cols = df.select_dtypes(include=[np.number]).columns
    for col in numeric_cols:
        if df[col].isnull().any():
            median_val = df[col].median()
            n_missing  = df[col].isnull().sum()
            df[col] = df[col].fillna(median_val)
            print(f"    → '{col}': filled {n_missing} NaN(s) with median ({median_val:.2f})")

    missing_after = df.isnull().sum().sum()
    print(f"[✔] Missing values after cleaning: {missing_after}\n")
    return df


# ─────────────────────────────────────────────
# 3. REMOVE OUTLIERS (IQR Method)
# ─────────────────────────────────────────────
def remove_outliers(df: pd.DataFrame, columns: list = None) -> pd.DataFrame:
    """Remove rows where numeric values fall outside 1.5×IQR bounds."""
    if columns is None:
        columns = ["StudyHours", "Attendance", "Marks"]

    original_size = len(df)
    for col in columns:
        if col not in df.columns:
            continue
        Q1 = df[col].quantile(0.25)
        Q3 = df[col].quantile(0.75)
        IQR = Q3 - Q1
        lower, upper = Q1 - 1.5 * IQR, Q3 + 1.5 * IQR
        df = df[(df[col] >= lower) & (df[col] <= upper)]

    removed = original_size - len(df)
    print(f"[✔] Outlier removal: {removed} row(s) removed → {len(df)} rows remain\n")
    return df.reset_index(drop=True)


# ─────────────────────────────────────────────
# 4. FEATURE ENGINEERING
# ─────────────────────────────────────────────
def feature_engineering(df: pd.DataFrame) -> pd.DataFrame:
    """Derive new meaningful features from existing columns."""

    # Performance category based on Marks
    bins   = [0, 40, 60, 75, 100]
    labels = ["Fail", "Average", "Good", "Excellent"]
    df["PerformanceCategory"] = pd.cut(df["Marks"], bins=bins, labels=labels, right=True)

    # Attendance status
    df["AttendanceStatus"] = df["Attendance"].apply(
        lambda x: "Regular" if x >= 75 else "Irregular"
    )

    # Study intensity band
    df["StudyBand"] = pd.cut(
        df["StudyHours"],
        bins=[0, 3, 6, 12],
        labels=["Low (<3h)", "Moderate (3–6h)", "High (>6h)"],
        right=True,
    )

    # Composite score (weighted)
    df["CompositeScore"] = (
        0.5 * df["Marks"] + 0.3 * df["Attendance"] + 0.2 * df["StudyHours"] * 10
    ).round(2)

    print("[✔] Feature engineering complete. New columns added:")
    print("    → PerformanceCategory, AttendanceStatus, StudyBand, CompositeScore\n")
    return df
