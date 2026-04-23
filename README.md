# 📌 Project Title

## Student Performance Analysis System

---

## 📌 Objective

This project analyzes a dataset of student academic records to uncover patterns
between study habits, attendance, and academic performance. It automates data
cleaning, feature engineering, statistical analysis, and insight extraction to
help educators identify at-risk students and understand factors that drive
academic success.

---

## 📌 Dataset Description

| Column      | Description                                  |
|-------------|----------------------------------------------|
| Name        | Student identifier                           |
| StudyHours  | Average daily study hours (numeric)          |
| Attendance  | Class attendance percentage (0–100)          |
| Marks       | Final examination marks (0–100)              |
| Gender      | Student gender (Male / Female)               |
| Department  | Academic department (CSE / ECE / ME / CE)    |

---

## 📌 Steps Performed

### 1. Data Loading
Read the CSV dataset using `pandas.read_csv()` and inspect shape and column types.

### 2. Data Cleaning
- Detected and imputed missing values using column-wise **medians** (robust to skew).
- Removed statistical outliers using the **IQR (1.5×)** method on StudyHours, Attendance, and Marks.

### 3. Feature Engineering
Four new derived columns are added:
- `PerformanceCategory` — Fail / Average / Good / Excellent (based on Marks bins)
- `AttendanceStatus` — Regular (≥75%) or Irregular (<75%)
- `StudyBand` — Low / Moderate / High intensity brackets
- `CompositeScore` — Weighted blend of Marks (50%), Attendance (30%), and StudyHours (20%)

### 4. Data Analysis
- **Basic Statistics** — Mean, Std Dev, Median, Min/Max for all key columns; pass/fail counts.
- **Top Students** — Ranked leaderboard of the top 10 performers.
- **Low Performers** — Students below the 40-mark threshold flagged for intervention.
- **Group Analysis** — Breakdown by Department, Gender, Attendance Status, and Performance Category.

---

## 📌 Key Insights

> Minimum 5 data-backed findings from the analysis:

1. **High attendance strongly improves marks.**
   Students with regular attendance (≥75%) consistently score significantly higher than those with irregular attendance.

2. **Study hours alone are not sufficient.**
   Several high-study-hour students still fail, indicating that attendance and engagement quality matter as much as raw study time.

3. **Irregular attendance is a leading predictor of failure.**
   The majority of failing students (Marks < 40) are found in the irregular attendance group, making attendance monitoring an effective early-warning tool.

4. **Department-level performance varies significantly.**
   Average marks differ across departments, pointing to differences in teaching quality, course difficulty, or student engagement levels.

5. **Students studying >6h/day score notably higher** than those studying <3h/day, but the gain plateaus — suggesting diminishing returns beyond a certain threshold.

6. **A composite score (Marks + Attendance + Study Hours) is a better performance proxy** than marks alone, as it accounts for students who perform poorly on exams but show consistent effort and presence.

7. **Gender differences in performance are minimal** across the dataset, indicating equitable academic outcomes independent of gender.

---

## 📌 How to Run

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run the analysis
python main.py
```

Output will be printed step-by-step to the terminal covering all analysis phases.

---

## 📁 Project Structure

```
student-performance-analysis/
│
├── data/
│   └── student_dataset.csv       # Raw input dataset
│
├── src/
│   ├── preprocess.py             # Data loading, cleaning, feature engineering
│   └── analysis.py               # Statistics, rankings, group analysis, insights
│
├── main.py                       # Orchestrator — runs all steps in sequence
├── requirements.txt              # Python dependencies
└── README.md                     # This file
```

---

*Submitted by: Aditya Prakash Gupta | B.Tech CSE | MPEC, Kanpur | AKTU*
