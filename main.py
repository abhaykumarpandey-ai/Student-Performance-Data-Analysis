# ==========================================
# STUDENT PERFORMANCE DATA ANALYSIS
# Codomax Digital Solutions - Week 1
# ==========================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Project Heading
print("=" * 55)
print("       STUDENT PERFORMANCE DATA ANALYSIS")
print("       Codomax Digital Solutions Internship")
print("=" * 55)

# Step 1: Load Student Dataset
data = pd.read_csv("students.csv")

print("\n1. STUDENT DATASET")
print("-" * 55)
print(data.to_string(index=False))

# Step 2: Display Dataset Information
print("\n2. DATASET INFORMATION")
print("-" * 55)
print("Total Students:", len(data))
print("Total Subjects:", 4)
print("Columns:", list(data.columns))

# Step 3: Calculate Total Marks
subjects = ["Math", "Science", "English", "Computer"]

data["Total_Marks"] = data[subjects].sum(axis=1)

# Step 4: Calculate Average Marks
data["Average"] = data[subjects].mean(axis=1)

# Step 5: Calculate Grades
def calculate_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    else:
        return "D"

data["Grade"] = data["Average"].apply(calculate_grade)

# Step 6: Display Performance Report
print("\n3. STUDENT PERFORMANCE REPORT")
print("-" * 55)
print(data.to_string(index=False))

# Step 7: Overall Class Performance
class_average = np.mean(data["Average"])

print("\n4. CLASS PERFORMANCE")
print("-" * 55)
print("Class Average:", round(class_average, 2))
print("Highest Average:", data["Average"].max())
print("Lowest Average:", data["Average"].min())

# Step 8: Find Topper
topper = data.loc[data["Average"].idxmax()]

print("\n5. TOPPER DETAILS")
print("-" * 55)
print("Student Name:", topper["Name"])
print("Average Marks:", round(topper["Average"], 2))
print("Grade:", topper["Grade"])

# Step 9: Check Missing Values
print("\n6. MISSING VALUES")
print("-" * 55)
print(data.isnull().sum())

# Step 10: Create Bar Chart
plt.figure(figsize=(10, 6))

plt.bar(data["Name"], data["Average"])

plt.title("Student Average Performance")
plt.xlabel("Student Names")
plt.ylabel("Average Marks")

plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("student_performance.png")
plt.show()

# Step 11: Save Final Analysis
data.to_csv("student_performance_report.csv", index=False)

print("\n7. PROJECT OUTPUT")
print("-" * 55)
print("Performance report saved successfully!")
print("Chart saved as student_performance.png")

print("\nPROJECT EXECUTED SUCCESSFULLY!")
print("=" * 55)