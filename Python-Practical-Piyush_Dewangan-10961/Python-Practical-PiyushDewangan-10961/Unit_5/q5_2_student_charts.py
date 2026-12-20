# Name     : Piyush Dewangan
# Roll No  : 10961
# Unit     : 5
# Question : 5.2 - Multi-Chart Student Performance Report
import os
import matplotlib
matplotlib.use("Agg")          # save charts without needing a display
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

BASE = os.path.dirname(os.path.abspath(__file__))
SUBJECTS = ["Hindi", "Maths", "Science", "English", "Computer"]

rng = np.random.default_rng(10961)
df = pd.DataFrame(rng.integers(35, 100, size=(22, 5)), columns=SUBJECTS)
df.insert(0, "Student", [f"Stu_{i:02d}" for i in range(1, 23)])
df["Total"] = df[SUBJECTS].sum(axis=1)
df["Percentage"] = df["Total"] / (len(SUBJECTS) * 100) * 100


def grade(p):
    return "A" if p >= 80 else "B" if p >= 65 else "C" if p >= 50 else "D" if p >= 40 else "F"


df["Grade"] = df["Percentage"].apply(grade)
subject_avg = df[SUBJECTS].mean()
grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"]).dropna()

print(df.round(2).to_string(index=False))
print("\nSubject averages:\n", subject_avg.round(2))
print("\nGrade distribution:\n", grade_counts)
df.to_csv(os.path.join(BASE, "student_data.csv"), index=False)

# (a) Bar chart
fig, ax = plt.subplots(figsize=(8, 5))
colors = plt.cm.viridis(np.linspace(0.2, 0.9, len(SUBJECTS)))
bars = ax.bar(subject_avg.index, subject_avg.values, color=colors, label="Average marks")
for b in bars:
    ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.5,
            f"{b.get_height():.1f}", ha="center", fontweight="bold")
ax.set_title("Average Marks per Subject", fontsize=14, fontweight="bold")
ax.set_xlabel("Subject")
ax.set_ylabel("Average Marks")
ax.set_ylim(0, 100)
ax.grid(axis="y", linestyle="--", alpha=0.6)
ax.legend()
fig.tight_layout()
fig.savefig(os.path.join(BASE, "bar_chart.png"), dpi=300)
plt.close(fig)

# (b) Pie chart with exploded top slice
fig, ax = plt.subplots(figsize=(7, 7))
explode = [0.1 if v == grade_counts.max() else 0 for v in grade_counts]
wedges, *_ = ax.pie(grade_counts, labels=grade_counts.index, explode=explode,
                    autopct="%1.1f%%", startangle=90, shadow=True,
                    colors=plt.cm.Set2.colors[:len(grade_counts)])
ax.legend(wedges, [f"Grade {g}" for g in grade_counts.index], title="Grades",
          loc="center left", bbox_to_anchor=(1, 0.5))
ax.set_title("Grade Distribution (%)", fontsize=14, fontweight="bold")
fig.tight_layout()
fig.savefig(os.path.join(BASE, "pie_chart.png"), dpi=300)
plt.close(fig)

# (c) Histogram
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=8, color="#3498db", edgecolor="black",
        label="Students")
ax.axvline(df["Percentage"].mean(), color="red", linestyle="--",
           label=f"Mean = {df['Percentage'].mean():.1f}%")
ax.set_title("Distribution of Overall Percentages", fontsize=14, fontweight="bold")
ax.set_xlabel("Percentage")
ax.set_ylabel("Number of Students")
ax.grid(True, linestyle=":", alpha=0.7)
ax.legend()
fig.tight_layout()
fig.savefig(os.path.join(BASE, "histogram.png"), dpi=300)
plt.close(fig)
print("\nSaved: bar_chart.png, pie_chart.png, histogram.png")
