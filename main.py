import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# data = {
#     "student_id" : [1,2,3,4,5],
#     "name": ["Bibek", "Dexter", "Rita", "Shyam", "Nisha"],
#     "math": [78, 85, np.nan, 66, 90],
#     "science": [72, 88, 91, np.nan, 95],
#     "english": [80, 75, 89, 70, np.nan]
# }

data = pd.read_csv("Datasets/student_performance.csv")

df = pd.DataFrame(data)
print(df)

df["math"] = df["math"].fillna(df["math"].mean())
df["science"] = df["science"].fillna(df["science"].mean())
df["english"] = df["english"].fillna(df["english"].mean())

# Calculating Total and Average Marks

df["total"] = df[["math", "science", "english"]].sum(axis=1)
df["average"] = df["total"] / 3

# Grade & Pass/Fail Status

df["result"] = np.where(df["average"] >= 40, "Pass", "Fail")

def grade(avg):
    if avg >= 80:
        return "A"
    elif avg >= 60:
        return "B"
    elif avg >= 40:
        return "C"
    else:
        return "F"

df["grade"] = df["average"].apply(grade)

# Top Performer

top_student = df.loc[df["average"].idxmax()]
print("The top performing Student is:")
print(top_student)

# Weak Student (average<50)

weak_students = df[df["average"] < 50]
print(weak_students)

# Subject-wise Statistics (Numpy)

subjects = ["math", "science", "english"]

for subject in subjects:
    print(
        subject,
        "Mean:", np.mean(df[subject]),
        "Max:", np.max(df[subject]),
        "Min:", np.min(df[subject])
    )

# Final Output

print(df)

# Average Marks per Student (Bar Chart)

plt.figure()
plt.bar(df["name"], df["average"])
plt.xlabel("Student Name")
plt.ylabel("Average Marks")
plt.title("Average Marks of Students")
plt.show()

# Subject-wise Average Marks

subjects = ["math", "science", "english"]
subject_means = [df[s].mean() for s in subjects]

plt.figure()
plt.bar(subjects, subject_means)
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.title("Subject-wise Average Marks")
plt.show()

# Grade Distribution (Bar Chart)

grade_counts = df["grade"].value_counts()

plt.figure()
plt.bar(grade_counts.index, grade_counts.values)
plt.xlabel("Grade")
plt.ylabel("Number of Students")
plt.title("Grade Distribution")
plt.show()

# Pass vs Fail (Pie Chart)

result_counts = df["result"].value_counts()

plt.figure()
plt.pie(result_counts.values, labels=result_counts.index, autopct="%1.1f%%")
plt.title("Pass vs Fail Ratio")
plt.show()







                     

