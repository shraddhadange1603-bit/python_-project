# Student Record and Academic Management System
# Academic Performance Analytics Dashboard
# Run: pip install streamlit pandas numpy matplotlib seaborn
#      streamlit run student_dashboard.py
#
# CSV columns required:
# Student_ID, Name, Subject, Semester, Marks, Attendance
# Attendance should be a percentage from 0 to 100.
# Each row represents one student's result in one subject/semester.
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
st.set_page_config(page_title="Academic Performance Dashboard", layout="wide")
st.title("Student Record and Academic Management System")
st.subheader("Academic Performance Analytics Dashboard")
REQUIRED_COLUMNS = [
    "Student_ID", "Name", "Subject", "Semester", "Marks", "Attendance"
]
# Sample data is shown when the user has not uploaded a CSV file.
def sample_data():
    return pd.DataFrame({
        "Student_ID": [101, 101, 102, 102, 103, 103, 104, 104, 105, 105],
        "Name": ["Aarav", "Aarav", "Diya", "Diya", "Ishaan", "Ishaan",
                 "Meera", "Meera", "Riya", "Riya"],
        "Subject": ["Python", "Maths"] * 5,
        "Semester": [1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        "Marks": [88, 76, 92, 85, 67, 72, 95, 91, 58, 64],
        "Attendance": [92, 90, 96, 94, 78, 80, 98, 97, 68, 72]
    })
uploaded_file = st.sidebar.file_uploader("Upload Student CSV", type=["csv"])
try:
    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
    else:
        st.info("Sample dataset is displayed. Upload your own CSV from the sidebar.")
        df = sample_data()
    # Check required fields.
    missing_columns = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing_columns:
        st.error("Missing columns: " + ", ".join(missing_columns))
        st.stop()
    # Data cleaning.
    df = df[REQUIRED_COLUMNS].copy()
    df["Marks"] = pd.to_numeric(df["Marks"], errors="coerce")
    df["Attendance"] = pd.to_numeric(df["Attendance"], errors="coerce
df["Marks"] = pd.to_numeric(df["Marks"], errors="coerce")
    df["Attendance"] = pd.to_numeric(df["Attendance"], errors="coerce")
    df["Semester"] = df["Semester"].astype(str)
    df["Name"] = df["Name"].fillna("Unknown")
    df["Subject"] = df["Subject"].fillna("Unknown")
    df = df.dropna(subset=["Student_ID", "Marks", "Attendance"])
    df = df.drop_duplicates()
    df["Marks"] = df["Marks"].clip(0, 100)
    df["Attendance"] = df["Attendance"].clip(0, 100)
    if df.empty:
        st.warning("No valid records found in the dataset.")
        st.stop()
    # Grade assignment.
    def get_grade(mark):
        if mark >= 90:
            return "A+"
        elif mark >= 80:
            return "A"
        elif mark >= 70:
            return "B"
        elif mark >= 60:
            return "C"
        elif mark >= 40:
            return "D"
        return "F"
    df["Grade"] = df["Marks"].apply(get_grade)
    # Sidebar filters.
    st.sidebar.header("Filters")
Page 1
    subjects = st.sidebar.multiselect(
        "Select Subject", sorted(df["Subject"].unique()),
        default=sorted(df["Subject"].unique())
    )
    semesters = st.sidebar.multiselect(
        "Select Semester", sorted(df["Semester"].unique()),
        default=sorted(df["Semester"].unique())
    )
    filtered = df[
        df["Subject"].isin(subjects) &
        df["Semester"].isin(semesters)
    ]
    if filtered.empty:
        st.warning("No records match the selected filters."
        st.stop()
    # Key performance indicators.
    total_students = filtered["Student_ID"].nunique()
    average_marks = filtered["Marks"].mean()
    highest_row = filtered.loc[filtered["Marks"].idxmax()]
    average_attendance = filtered["Attendance"].mean()
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Students", total_students)
    c2.metric("Average Marks", f"{average_marks:.2f}")
    c3.metric("Highest Scorer", str(highest_row["Name"]))
    c4.metric("Average Attendance", f"{average_attendance:.2f}%")
    st.divider()
    # NumPy statistical analysis.
    marks = filtered["Marks"].to_numpy()
    st.header("Statistical Analysis (NumPy)")
    a, b, c, d, e = st.columns(5)
    a.metric("Mean", f"{np.mean(marks):.2f}")
    b.metric("Median", f"{np.median(marks):.2f}")
    c.metric("Maximum", f"{np.max(marks):.2f}")
    d.metric("Minimum", f"{np.min(marks):.2f}")
    e.metric("Std. Deviation", f"{np.std(marks):.2f}")
    # Subject-wise performance.
    st.header("Subject-wise Performance")
    subject_avg = filtered.groupby("Subject")["Marks"].mean().sort_values(ascending=False)
    fig, ax = plt.subplots()
    subject_avg.plot(kind="bar", ax=ax)
    ax.set_ylabel("Average Marks")
    ax.set_xlabel("Subject")
    ax.set_title("Average Marks by Subject")
    ax.set_ylim(0, 100)
    st.pyplot(fig)
    plt.close(fig)
    # Grade distribution.
    st.header("Grade Distribution")
    grade_order = ["A+", "A", "B", "C", "D", "F"]
    grade_counts = filtered["Grade"].value_counts().reindex(grade_order, fill_value=0)
    fig, ax = plt.subplots()
    grade_counts.plot(kind="pie", autopct="%1.1f%%", ax=ax, ylabel="")
    ax.set_title("Grade Distribution")
    st.pyplot(fig)
    plt.close(fig)
    # Attendance comparison.
    st.header("Attendance Analysis")
    attendance_avg = filtered.groupby("Name")["Attendance"].mean().sort_values()
    fig, ax = plt.subplots()
    attendance_avg.plot(kind="bar", ax=ax)
    ax.set_ylabel("Attendance (%)")
    ax.set_xlabel("Student")
    ax.set_title("Average Attendance by Student")
    ax.set_ylim(0, 100)
    st.pyplot(fig)
    plt.close(fig)
    # Marks distribution histogram.
    st.header("Marks Distribution")
    fig, ax = plt.subplots()
    sns.histplot(filtered["Marks"], bins=10, kde=True, ax=ax
    ax.set_title("Distribution of Student Marks")
    st.pyplot(fig)
    plt.close(fig)
    # Semester trend.
    st.header("Semester Performance Trend")
    semester_avg = filtered.groupby("Semester")["Marks"].mean()
    fig, ax = plt.subplots()
    semester_avg.plot(kind="line", marker="o", ax=ax)
    ax.set_xlabel("Semester")
    ax.set_ylabel("Average Marks")
    ax.set_title("Average Marks by Semester")
    ax.set_ylim(0, 100)
Page 2
    st.pyplot(fig)
    plt.close(fig)
    # Top performers and students needing support.
    st.header("Student Performance Summary")
    student_summary = (
        filtered.groupby(["Student_ID", "Name"], as_index=False)
        .agg(Average_Marks=("Marks", "mean"),
             Average_Attendance=("Attendance", "mean"))
    )
    student_summary["Grade"] = student_summary["Average_Marks"].apply(get_grade)
    st.subheader("Top Performing Students")
    st.dataframe(student_summary.sort_values("Average_Marks", ascending=False).head(10),
                 use_container_width=True)
    st.subheader("Students Requiring Academic Support")
    support = student_summary[
        (student_summary["Average_Marks"] < 40) |
        (student_summary["Average_Attendance"] < 75)
    ]
    if support.empty:
        st.success("No students currently meet the support criteria.")
    else:
        st.dataframe(support, use_container_width=True)
    # Complete filtered records and downloadable report.
    st.header("Student Records")
    st.dataframe(filtered, use_container_width=True)
    csv_data = filtered.to_csv(index=False).encode("utf-8")
    st.download_button(
        "Download Cleaned Analysis CSV",
        data=csv_data,
        file_name="cleaned_student_records.csv",
        mime="text/csv"
    )
    report = student_summary.to_csv(index=False).encode("utf-8")
    st.download_button(
        "Download Student Performance Report",
        data=report,
        file_name="student_performance_report.csv"
        mime="text/csv"
    )
except Exception as error:
    st.error(f"An error occurred: {error}"