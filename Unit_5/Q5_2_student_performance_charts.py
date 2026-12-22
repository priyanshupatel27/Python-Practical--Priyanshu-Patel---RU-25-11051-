# Name: Priyanshu Patel
# Roll No: RU-25-11051
# Unit: 5
# Question No: 5.2
# Program: Multi-Chart Student Performance Report

import matplotlib
matplotlib.use("Agg")  # save charts to files without needing a display
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

SUBJECTS = ["Maths", "Physics", "Chemistry", "English", "Computer"]
NAMES = ["Aarav", "Bhavya", "Chetan", "Diya", "Esha", "Farhan", "Gauri", "Harsh",
         "Isha", "Jay", "Kavya", "Lakshay", "Meera", "Nikhil", "Omkar", "Pooja",
         "Qasim", "Riya", "Sahil", "Tanvi", "Uday", "Vani", "Wasim", "Yash"]
GRADE_ORDER = ["A", "B", "C", "D", "F"]
PASS_MARK = 40


def build_students(path):
    """Create a dataset of 24 students x 5 subjects and save it as CSV."""
    rng = np.random.default_rng(seed=11)
    data = {
        "Roll_No": [f"S{i:02d}" for i in range(1, len(NAMES) + 1)],
        "Name": NAMES,
    }
    for subject in SUBJECTS:
        data[subject] = rng.integers(35, 101, size=len(NAMES))
    df = pd.DataFrame(data)
    df.to_csv(path, index=False)
    return df


def grade_for(percentage):
    if percentage >= 75:
        return "A"
    if percentage >= 60:
        return "B"
    if percentage >= 50:
        return "C"
    if percentage >= 40:
        return "D"
    return "F"


def add_metrics(df):
    df["Total"] = df[SUBJECTS].sum(axis=1)
    df["Percentage"] = df["Total"] / len(SUBJECTS)
    df["Grade"] = df["Percentage"].apply(grade_for)
    return df


def bar_chart(subject_avgs, path):
    fig, ax = plt.subplots(figsize=(9, 5.5))
    colors = plt.cm.Set2(np.linspace(0, 1, len(subject_avgs)))
    bars = ax.bar(subject_avgs.index, subject_avgs.values, color=colors,
                  edgecolor="black", label="Average marks")
    ax.bar_label(bars, fmt="%.1f", padding=3)
    ax.axhline(PASS_MARK, color="red", linestyle="--", label=f"Pass mark ({PASS_MARK})")
    ax.set_title("Average Marks per Subject", fontsize=14, fontweight="bold")
    ax.set_xlabel("Subject")
    ax.set_ylabel("Average marks (out of 100)")
    ax.set_ylim(0, 100)
    ax.grid(axis="y", linestyle=":", alpha=0.7)
    ax.legend()
    fig.tight_layout()
    fig.savefig(path, dpi=300)
    plt.close(fig)


def pie_chart(grade_counts, path):
    grade_counts = grade_counts[grade_counts > 0]
    top = grade_counts.idxmax()
    explode = [0.12 if grade == top else 0 for grade in grade_counts.index]
    fig, ax = plt.subplots(figsize=(7, 7))
    ax.pie(grade_counts.values, labels=grade_counts.index, autopct="%1.1f%%",
           explode=explode, startangle=90, shadow=True,
           colors=plt.cm.Pastel1(np.arange(len(grade_counts))))
    ax.set_title("Grade Distribution (%)", fontsize=14, fontweight="bold")
    ax.legend(title="Grades", loc="upper left", bbox_to_anchor=(1.0, 1.0))
    fig.tight_layout()
    fig.savefig(path, dpi=300)
    plt.close(fig)


def histogram(percentages, path):
    fig, ax = plt.subplots(figsize=(9, 5.5))
    ax.hist(percentages, bins=8, color="steelblue", edgecolor="black", label="Students")
    mean = percentages.mean()
    ax.axvline(mean, color="orange", linewidth=2, label=f"Class mean ({mean:.1f}%)")
    ax.set_title("Distribution of Overall Percentages", fontsize=14, fontweight="bold")
    ax.set_xlabel("Overall percentage")
    ax.set_ylabel("Number of students")
    ax.grid(linestyle=":", alpha=0.7)
    ax.legend()
    fig.tight_layout()
    fig.savefig(path, dpi=300)
    plt.close(fig)


def main():
    pd.set_option("display.width", 120)
    df = add_metrics(build_students("students_raw.csv"))
    df.to_csv("students_with_grades.csv", index=False)

    subject_avgs = df[SUBJECTS].mean().round(2)
    grade_counts = df["Grade"].value_counts().reindex(GRADE_ORDER, fill_value=0)

    print("Subject averages:")
    print(subject_avgs.to_string(), "\n")
    print("Grade distribution:")
    print(grade_counts.to_string(), "\n")
    print(df[["Roll_No", "Name", "Total", "Percentage", "Grade"]].head(5).to_string(index=False))

    bar_chart(subject_avgs, "bar_chart_subject_averages.png")
    pie_chart(grade_counts, "pie_chart_grade_distribution.png")
    histogram(df["Percentage"], "histogram_overall_percentages.png")
    print("\nSaved: bar_chart_subject_averages.png, pie_chart_grade_distribution.png, "
          "histogram_overall_percentages.png")


if __name__ == "__main__":
    main()
