# Name: Sourav Kumar | Roll No: RU-25-11453 | Unit: 5 | Question: 5.2
# Multi-Chart Student Performance Report

import pandas as pd
import matplotlib.pyplot as plt

def main():
    data = {
        "Name": [f"Student_{i:02d}" for i in range(1, 21)],
        "Python": [78, 85, 92, 67, 74, 88, 59, 95, 81, 72, 69, 90, 84, 76, 63, 87, 93, 71, 80, 66],
        "Math":   [82, 79, 89, 70, 68, 91, 61, 94, 77, 75, 73, 86, 88, 72, 65, 90, 96, 69, 83, 64],
        "DSA":    [75, 88, 94, 65, 71, 85, 58, 97, 79, 74, 70, 92, 86, 73, 62, 89, 95, 68, 82, 67],
        "AI_ML":  [80, 86, 91, 72, 76, 89, 63, 96, 83, 78, 71, 93, 87, 75, 66, 90, 94, 73, 85, 69],
        "DBMS":   [77, 84, 90, 68, 73, 87, 60, 93, 80, 76, 72, 89, 85, 74, 64, 88, 92, 70, 81, 65]
    }
    df = pd.DataFrame(data)
    subjects = ["Python", "Math", "DSA", "AI_ML", "DBMS"]
    df["Total"] = df[subjects].sum(axis=1)
    df["Percentage"] = df["Total"] / (len(subjects) * 100) * 100
    df["Grade"] = pd.cut(df["Percentage"], bins=[-1, 50, 60, 70, 80, 100],
                         labels=["F", "D", "C", "B", "A"])
    print("Subject averages:\\n", df[subjects].mean().round(2))
    print("\\nStudent results:\\n", df[["Name", "Total", "Percentage", "Grade"]].to_string(index=False))

    averages = df[subjects].mean()
    fig, axes = plt.subplots(1, 3, figsize=(16, 5))
    bars = axes[0].bar(subjects, averages, label="Average marks")
    axes[0].bar_label(bars, fmt="%.1f")
    axes[0].set_title("Average Marks by Subject")
    axes[0].set_ylabel("Average marks")
    axes[0].grid(axis="y", alpha=0.3)
    axes[0].legend()

    grade_counts = df["Grade"].value_counts().sort_index()
    axes[1].pie(grade_counts, labels=grade_counts.index, autopct="%1.1f%%",
                explode=[0.08 if x == grade_counts.max() else 0 for x in grade_counts],
                startangle=90)
    axes[1].set_title("Grade Distribution")

    axes[2].hist(df["Percentage"], bins=6, edgecolor="black", label="Students")
    axes[2].set_title("Percentage Distribution")
    axes[2].set_xlabel("Overall percentage")
    axes[2].set_ylabel("Number of students")
    axes[2].grid(axis="y", alpha=0.3)
    axes[2].legend()

    fig.suptitle("Student Performance Report")
    fig.tight_layout()
    fig.savefig("student_performance_charts.png", dpi=300, bbox_inches="tight")
    df.to_csv("student_performance.csv", index=False)
    print("\\nSaved student_performance_charts.png and student_performance.csv")
    plt.show()

if __name__ == "__main__":
    main()
