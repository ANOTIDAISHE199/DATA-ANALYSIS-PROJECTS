import pandas as pd
import matplotlib.pyplot as plt


student = { "NAME": ["ASHA","BRIAN", "CHIPO", "DAVID", "ESTHER", "FARAI","GRACE", "HASSAN"],
            "MATHS": [ 78,45,92,60,35,70,88,55],
            "ENGLISH": [85,52,88,58,42,75,91,49],
            "SCIENCE": [72,48,95,65,40,68,84,62]
}

df  = pd.DataFrame(student)

print(df)




subjects = ["MATHS", "ENGLISH", "SCIENCE"]

df["average"] = df[subjects].mean(axis=1)

def grade(avg):
    if avg >= 80: return "A"
    elif avg >= 70: return "B"
    elif avg >= 60: return "C"
    elif avg >= 50: return "D"
    return "F"

df["grade"] = df["average"].apply(grade)
df["passed"] = df["average"] >= 50

print(df)
print("\nSubject averages:\n", df[subjects].mean())
print(f"\nPass rate: {df['passed'].mean() * 100:.1f}%")
print("Top student:", df.loc[df["average"].idxmax(), "NAME"])

df["grade"].value_counts().sort_index().plot(kind="bar")
plt.title("Grade distribution")
plt.xlabel("Grade")
plt.ylabel("Number of students")
plt.show()



df.to_csv("student_results.csv", index=False)

print("CSV file saved successfully")
