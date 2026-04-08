import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv(r"C:\Users\ankit patel\Desktop\Book1.csv")

# ----------------------------
# Data Preparation
# ----------------------------
df["Placement Rate"] = (df["Students_Placed"] / df["Students_Enrolled"]) * 100
df["Completion Rate"] = (df["Students_Completed"] / df["Students_Enrolled"]) * 100

# KPI Metrics
total_enrolled = df["Students_Enrolled"].sum()
total_completed = df["Students_Completed"].sum()
total_placed = df["Students_Placed"].sum()
avg_fees = df["Avg_Course_Fees_INR"].mean()
avg_salary = df["Avg_Salary_INR"].mean()
overall_placement_rate = (total_placed / total_enrolled) * 100

print("===== KPI METRICS =====")
print("Total Enrolled:", total_enrolled)
print("Total Completed:", total_completed)
print("Total Placed:", total_placed)
print("Average Fees:", round(avg_fees, 2))
print("Average Salary:", round(avg_salary, 2))
print("Overall Placement Rate:", round(overall_placement_rate, 2), "%")

# Year-wise data
year_data = df.groupby("Year").sum(numeric_only=True)
year_data["Year Placement Rate"] = (year_data["Students_Placed"] / year_data["Students_Enrolled"]) * 100

# Totals for Pie Chart
total_enrolled = df["Students_Enrolled"].sum()
total_completed = df["Students_Completed"].sum()

# ----------------------------
# Create Dashboard Layout (Smaller)
# ----------------------------
fig, axes = plt.subplots(3, 3, figsize=(10, 7))
fig.suptitle("EdTech Dashboard – Madhya Pradesh", fontsize=12)

# 1. Enrolled vs Placed
axes[0, 0].bar(df["Platform"], df["Students_Enrolled"], label="Enrolled")
axes[0, 0].bar(df["Platform"], df["Students_Placed"], label="Placed")
axes[0, 0].set_title("Enrolled vs Placed", fontsize=8)
axes[0, 0].tick_params(axis='x', rotation=90, labelsize=6)
axes[0, 0].legend(fontsize=6)

# 2. Fees Comparison
axes[0, 1].barh(df["Platform"], df["Avg_Course_Fees_INR"])
axes[0, 1].set_title("Course Fees", fontsize=8)
axes[0, 1].tick_params(labelsize=6)

# 3. Salary Comparison
axes[0, 2].barh(df["Platform"], df["Avg_Salary_INR"])
axes[0, 2].set_title("Average Salary", fontsize=8)
axes[0, 2].tick_params(labelsize=6)

# 4. Year-wise Growth
axes[1, 0].plot(year_data.index, year_data["Students_Enrolled"], marker='o', label="Enrolled")
axes[1, 0].plot(year_data.index, year_data["Students_Placed"], marker='o', label="Placed")
axes[1, 0].set_title("Year Growth", fontsize=8)
axes[1, 0].legend(fontsize=6)
axes[1, 0].grid(True)

# 5. Enrolled vs Completed Pie Chart
axes[1, 1].pie(
    [total_enrolled, total_completed],
    labels=["Enrolled", "Completed"],
    autopct='%1.1f%%',
    startangle=90,
    textprops={'fontsize': 6}
)
axes[1, 1].set_title("Enrolled vs Completed", fontsize=8)

# 6. Placement Rate Trend
axes[1, 2].plot(year_data.index, year_data["Year Placement Rate"], marker='o')
axes[1, 2].set_title("Placement Trend", fontsize=8)
axes[1, 2].grid(True)

# 7. Completion Rate by Platform
axes[2, 0].bar(df["Platform"], df["Completion Rate"])
axes[2, 0].set_title("Completion Rate", fontsize=8)
axes[2, 0].tick_params(axis='x', rotation=90, labelsize=6)

# 8. Placement Rate by Platform
axes[2, 1].bar(df["Platform"], df["Placement Rate"])
axes[2, 1].set_title("Placement Rate", fontsize=8)
axes[2, 1].tick_params(axis='x', rotation=90, labelsize=6)

# 9. Student Funnel
funnel = [total_enrolled, total_completed, total_placed]
labels = ["Enrolled", "Completed", "Placed"]
axes[2, 2].bar(labels, funnel)
axes[2, 2].set_title("Student Funnel", fontsize=8)

# Layout
plt.tight_layout()
plt.subplots_adjust(top=0.92)

# Save Dashboard
plt.savefig("edtech_dashboard_mp.png", dpi=300, bbox_inches='tight')

plt.show()