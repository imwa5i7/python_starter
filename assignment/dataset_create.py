import numpy as np
import pandas as pd

# Reproducibility
np.random.seed(42)

# Number of employees
N = 500

# ---------------------------------------------------------
# 1. Basic employee information
# ---------------------------------------------------------

employee_id = [f"EMP{i:04d}" for i in range(1, N + 1)]

age = np.random.randint(20, 61, N)

experience_years = np.clip(
    age - np.random.randint(20, 30, N),
    0,
    35
)

departments = [
    "Administration",
    "IT",
    "Finance",
    "HR",
    "Data Entry",
    "Customer Support"
]

department = np.random.choice(
    departments,
    N,
    p=[0.18, 0.18, 0.14, 0.12, 0.20, 0.18]
)

job_roles = [
    "Computer Operator",
    "Data Entry Operator",
    "Office Assistant",
    "IT Support",
    "Administrative Assistant",
    "Customer Support Representative"
]

job_role = np.random.choice(
    job_roles,
    N,
    p=[0.28, 0.20, 0.15, 0.12, 0.13, 0.12]
)

education_levels = [
    "Intermediate",
    "Diploma",
    "Bachelor's",
    "Master's"
]

education_level = np.random.choice(
    education_levels,
    N,
    p=[0.20, 0.20, 0.45, 0.15]
)

employment_types = [
    "Full-Time",
    "Part-Time",
    "Contract"
]

employment_type = np.random.choice(
    employment_types,
    N,
    p=[0.75, 0.10, 0.15]
)

shifts = [
    "Morning",
    "Evening",
    "Night"
]

shift = np.random.choice(
    shifts,
    N,
    p=[0.55, 0.30, 0.15]
)

# ---------------------------------------------------------
# 2. Work-related numerical features
# ---------------------------------------------------------

daily_work_hours = np.clip(
    np.random.normal(8, 1.1, N),
    5,
    12
).round(1)

computer_usage_hours = np.clip(
    daily_work_hours - np.random.normal(1.0, 0.5, N),
    3,
    11
).round(1)

typing_speed_wpm = np.clip(
    np.random.normal(45, 12, N),
    20,
    90
).round(0)

# More experienced employees tend to complete more tasks
tasks_completed = (
    18
    + experience_years * 0.6
    + typing_speed_wpm * 0.25
    + np.random.normal(0, 5, N)
)

tasks_completed = np.clip(
    tasks_completed,
    5,
    70
).round(0)

break_minutes = np.clip(
    np.random.normal(55, 18, N),
    15,
    120
).round(0)

attendance_percentage = np.clip(
    np.random.normal(92, 5, N),
    70,
    100
).round(1)

overtime_hours = np.clip(
    np.random.exponential(3, N),
    0,
    20
).round(1)

internet_usage_hours = np.clip(
    np.random.normal(1.5, 0.8, N),
    0.1,
    5
).round(1)

training_hours = np.clip(
    np.random.normal(12, 7, N),
    0,
    40
).round(1)

job_satisfaction = np.random.randint(1, 6, N)

# ---------------------------------------------------------
# 3. Workload
# ---------------------------------------------------------

workload_score = (
    tasks_completed * 0.7
    + overtime_hours * 2
    + daily_work_hours * 2
    + np.random.normal(0, 8, N)
)

workload_level = pd.cut(
    workload_score,
    bins=[-np.inf, 45, 65, np.inf],
    labels=["Low", "Medium", "High"]
)

# ---------------------------------------------------------
# 4. Productivity score
# ---------------------------------------------------------

productivity_score = (
    tasks_completed * 1.5
    + typing_speed_wpm * 0.35
    + attendance_percentage * 0.8
    + training_hours * 0.4
    + job_satisfaction * 5
    + computer_usage_hours * 2
    - break_minutes * 0.12
    - internet_usage_hours * 4
    - overtime_hours * 0.8
    + np.random.normal(0, 12, N)
)

# ---------------------------------------------------------
# 5. Convert productivity score into classes
# ---------------------------------------------------------

productivity_level = pd.qcut(
    productivity_score,
    q=[0, 0.33, 0.67, 1],
    labels=["Low", "Medium", "High"]
)

# ---------------------------------------------------------
# 6. Create DataFrame
# ---------------------------------------------------------

df = pd.DataFrame({
    "employee_id": employee_id,
    "age": age,
    "experience_years": experience_years,
    "daily_work_hours": daily_work_hours,
    "tasks_completed": tasks_completed,
    "typing_speed_wpm": typing_speed_wpm,
    "computer_usage_hours": computer_usage_hours,
    "break_minutes": break_minutes,
    "attendance_percentage": attendance_percentage,
    "overtime_hours": overtime_hours,
    "internet_usage_hours": internet_usage_hours,
    "training_hours": training_hours,
    "job_satisfaction": job_satisfaction,
    "department": department,
    "job_role": job_role,
    "education_level": education_level,
    "employment_type": employment_type,
    "shift": shift,
    "workload_level": workload_level,
    "productivity_level": productivity_level
})

# ---------------------------------------------------------
# 7. Add missing values
# ---------------------------------------------------------

missing_columns = [
    "age",
    "experience_years",
    "daily_work_hours",
    "typing_speed_wpm",
    "computer_usage_hours",
    "break_minutes",
    "attendance_percentage",
    "training_hours",
    "job_satisfaction",
    "department",
    "education_level"
]

for column in missing_columns:
    number_of_missing = int(N * 0.05)

    missing_indices = np.random.choice(
        df.index,
        size=number_of_missing,
        replace=False
    )

    df.loc[missing_indices, column] = np.nan

# ---------------------------------------------------------
# 8. Add realistic outliers
# ---------------------------------------------------------

# Very high overtime
outlier_indices = np.random.choice(df.index, 8, replace=False)
df.loc[outlier_indices, "overtime_hours"] = np.random.uniform(
    18, 30, 8
).round(1)

# Very high internet usage
outlier_indices = np.random.choice(df.index, 6, replace=False)
df.loc[outlier_indices, "internet_usage_hours"] = np.random.uniform(
    5, 9, 6
).round(1)

# Very high break time
outlier_indices = np.random.choice(df.index, 6, replace=False)
df.loc[outlier_indices, "break_minutes"] = np.random.randint(
    120, 180, 6
)

# ---------------------------------------------------------
# 9. Add duplicate records
# ---------------------------------------------------------

duplicates = df.sample(
    n=5,
    random_state=42
)

df = pd.concat(
    [df, duplicates],
    ignore_index=True
)

# ---------------------------------------------------------
# 10. Shuffle dataset
# ---------------------------------------------------------

df = df.sample(
    frac=1,
    random_state=42
).reset_index(drop=True)

# ---------------------------------------------------------
# 11. Save dataset
# ---------------------------------------------------------

file_name = "office_employee_productivity.csv"

df.to_csv(
    file_name,
    index=False
)

# ---------------------------------------------------------
# 12. Display information
# ---------------------------------------------------------

print("=" * 60)
print("OFFICE EMPLOYEE PRODUCTIVITY DATASET")
print("=" * 60)

print("\nDataset created successfully!")
print(f"File: {file_name}")

print("\nDataset shape:")
print(df.shape)

print("\nFirst 5 records:")
print(df.head())

print("\nColumn information:")
print(df.info())

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate records:")
print(df.duplicated().sum())

print("\nProductivity class distribution:")
print(df["productivity_level"].value_counts())

print("\nDataset saved successfully.")