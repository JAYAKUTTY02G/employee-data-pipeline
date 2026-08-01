import pandas as pd

# =====================================
# STEP 1 : Extract (Read CSV)
# =====================================

print("=" * 50)
print("EMPLOYEE DATA PIPELINE")
print("=" * 50)

df = pd.read_csv("employees.csv")

print("\nOriginal Dataset")
print(df)

print("\nShape:", df.shape)

# =====================================
# STEP 2 : Clean Data
# =====================================

print("\nRemoving Duplicate Records...")

duplicates = df.duplicated().sum()
df = df.drop_duplicates()

print("Duplicates Removed:", duplicates)

print("\nHandling Missing Values...")

# Fill Age with average age
df["Age"] = df["Age"].fillna(df["Age"].mean())

# Fill Salary with average salary
df["Salary"] = df["Salary"].fillna(df["Salary"].mean())

# Fill City with Unknown
df["City"] = df["City"].fillna("Unknown")

print("\nMissing Values After Cleaning")
print(df.isnull().sum())

# =====================================
# STEP 3 : Data Transformation
# =====================================

print("\nTransforming Data...")

# Department in Uppercase
df["Department"] = df["Department"].str.upper()

# Name in Title Case
df["Name"] = df["Name"].str.title()

# Create Annual Salary
df["AnnualSalary"] = df["Salary"] * 12

# Salary Category
df["SalaryCategory"] = df["Salary"].apply(
    lambda x: "High" if x >= 60000 else "Medium"
)

# Round Age
df["Age"] = df["Age"].round(0).astype(int)

# =====================================
# STEP 4 : Load (Save Processed Data)
# =====================================

output_file = "processed_employees.csv"
df.to_csv(output_file, index=False)

print("\nProcessed Dataset Saved Successfully!")

# =====================================
# STEP 5 : Summary Report
# =====================================

report = f"""
===============================
EMPLOYEE DATA SUMMARY REPORT
===============================

Total Employees : {len(df)}

Departments :
{df['Department'].value_counts()}

Average Age :
{round(df['Age'].mean(),2)}

Average Salary :
{round(df['Salary'].mean(),2)}

Highest Salary :
{df['Salary'].max()}

Lowest Salary :
{df['Salary'].min()}

City Distribution :
{df['City'].value_counts()}

Salary Categories :
{df['SalaryCategory'].value_counts()}

===============================
Pipeline Completed Successfully
===============================
"""

print(report)

with open("summary_report.txt", "w") as file:
    file.write(report)

print("Summary Report Saved!")

print("\nFinal Dataset")
print(df)