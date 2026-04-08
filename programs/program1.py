import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv(r"C:\Users\ankit patel\Desktop\Book1.csv")


print("Columns in dataset:", df.columns)

# Rename columns (adjust based on your CSV)
df.columns = df.columns.str.strip()

# Change column names here if different
fees_col = "Fees"
salary_col = "Average Salary"
company_col = "Company"
placement_col = "Placement"

# Convert to numeric
df["Fees Numeric"] = df[fees_col].astype(str).str.replace(r"[^\d]", "", regex=True)
df["Fees Numeric"] = pd.to_numeric(df["Fees Numeric"], errors='coerce')

df["Salary Numeric"] = df[salary_col].astype(str).str.replace(r"[^\d]", "", regex=True)
df["Salary Numeric"] = pd.to_numeric(df["Salary Numeric"], errors='coerce')

# KPI
print("\n----- Dashboard Summary -----")
print("Total Companies:", df.shape[0])
print("Average Fees:", int(df["Fees Numeric"].mean()))
print("Average Salary:", int(df["Salary Numeric"].mean()))
print("-----------------------------")

# Fees Chart
plt.figure()
plt.barh(df[company_col], df["Fees Numeric"])
plt.xlabel("Fees")
plt.ylabel("Company")
plt.title("EdTech Fees Comparison")
plt.show()

# Salary Chart
plt.figure()
plt.barh(df[company_col], df["Salary Numeric"])
plt.xlabel("Salary (LPA)")
plt.ylabel("Company")
plt.title("Salary Comparison")
plt.show()

# Placement Chart
placement_counts = df[placement_col].value_counts()

plt.figure()
placement_counts.plot(kind="bar")
plt.title("Placement Support Types")
plt.xlabel("Placement Type")
plt.ylabel("Count")
plt.show()

# Scatter Plot
plt.figure()
plt.scatter(df["Fees Numeric"], df["Salary Numeric"])
plt.xlabel("Fees")
plt.ylabel("Salary (LPA)")
plt.title("Fees vs Salary")
plt.show()