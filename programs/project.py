import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ----------------------------
# Page Config
# ----------------------------
st.set_page_config(page_title="EdTech Dashboard MP", layout="wide")

st.title("📊 EdTech Dashboard – Madhya Pradesh")

# ----------------------------
# Load Data
# ----------------------------
df = pd.read_csv(r"C:\Users\ankit patel\Desktop\Book1.csv")

# ----------------------------
# Data Preparation
# ----------------------------
df["Placement Rate"] = (df["Students_Placed"] / df["Students_Enrolled"]) * 100
df["Completion Rate"] = (df["Students_Completed"] / df["Students_Enrolled"]) * 100

# ----------------------------
# KPI Metrics
# ----------------------------
total_enrolled = df["Students_Enrolled"].sum()
total_completed = df["Students_Completed"].sum()
total_placed = df["Students_Placed"].sum()
placement_rate = (total_placed / total_enrolled) * 100
avg_fees = df["Avg_Course_Fees_INR"].mean()
avg_salary = df["Avg_Salary_INR"].mean()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Enrolled", int(total_enrolled))
col2.metric("Completed", int(total_completed))
col3.metric("Placed", int(total_placed))
col4.metric("Placement %", round(placement_rate, 2))

# ----------------------------
# Year-wise Data
# ----------------------------
year_data = df.groupby("Year").sum(numeric_only=True)
year_data["Year Placement Rate"] = (year_data["Students_Placed"] / year_data["Students_Enrolled"]) * 100

# ----------------------------
# Charts Row 1
# ----------------------------
col1, col2, col3 = st.columns(3)

# Enrolled vs Placed
with col1:
    st.subheader("Enrolled vs Placed")
    fig, ax = plt.subplots(figsize=(4,3))
    ax.bar(df["Platform"], df["Students_Enrolled"], label="Enrolled")
    ax.bar(df["Platform"], df["Students_Placed"], label="Placed")
    plt.xticks(rotation=90, fontsize=6)
    ax.legend(fontsize=6)
    st.pyplot(fig)

# Fees
with col2:
    st.subheader("Course Fees")
    fig, ax = plt.subplots(figsize=(4,3))
    ax.barh(df["Platform"], df["Avg_Course_Fees_INR"])
    st.pyplot(fig)

# Salary
with col3:
    st.subheader("Average Salary")
    fig, ax = plt.subplots(figsize=(4,3))
    ax.barh(df["Platform"], df["Avg_Salary_INR"])
    st.pyplot(fig)

# ----------------------------
# Charts Row 2
# ----------------------------
col1, col2, col3 = st.columns(3)

# Year Growth
with col1:
    st.subheader("Year Growth")
    fig, ax = plt.subplots(figsize=(4,3))
    ax.plot(year_data.index, year_data["Students_Enrolled"], marker='o')
    ax.plot(year_data.index, year_data["Students_Placed"], marker='o')
    st.pyplot(fig)

# Pie Chart
with col2:
    st.subheader("Enrolled vs Completed")
    fig, ax = plt.subplots(figsize=(4,3))
    ax.pie(
        [total_enrolled, total_completed],
        labels=["Enrolled", "Completed"],
        autopct='%1.1f%%'
    )
    st.pyplot(fig)

# Placement Trend
with col3:
    st.subheader("Placement Trend")
    fig, ax = plt.subplots(figsize=(4,3))
    ax.plot(year_data.index, year_data["Year Placement Rate"], marker='o')
    st.pyplot(fig)

# ----------------------------
# Charts Row 3
# ----------------------------
col1, col2, col3 = st.columns(3)

# Completion Rate
with col1:
    st.subheader("Completion Rate")
    fig, ax = plt.subplots(figsize=(4,3))
    ax.bar(df["Platform"], df["Completion Rate"])
    plt.xticks(rotation=90, fontsize=6)
    st.pyplot(fig)

# Placement Rate
with col2:
    st.subheader("Placement Rate")
    fig, ax = plt.subplots(figsize=(4,3))
    ax.bar(df["Platform"], df["Placement Rate"])
    plt.xticks(rotation=90, fontsize=6)
    st.pyplot(fig)

# Funnel
with col3:
    st.subheader("Student Funnel")
    fig, ax = plt.subplots(figsize=(4,3))
    ax.bar(["Enrolled", "Completed", "Placed"],
           [total_enrolled, total_completed, total_placed])
    st.pyplot(fig)