students = [
    {
        "Roll_no": 1,
        "Marks": [55, 67, 87]
    },
    {
        "Roll_no": 2,
        "Marks": [89, 97, 99]
    },
    {
        "Roll_no": 3,
        "Marks": [45, 34, 87]
    },
    {
        "Roll_no": 4,
        "Marks": [33, 55, 1]
    },
    {
        "Roll_no": 5,
        "Marks": [66, 11, 12]
    }
]

for student in students:
    total = sum(student["Marks"])
    percentage = total / len(student["Marks"])

    if percentage >= 90:
        grade = "A+"
    elif percentage >= 70:
        grade = "B"
    elif percentage >= 50:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "F"

    student["Total"] = total
    student["Percentage"] = percentage
    student["Grade"] = grade

for student in students:
    print(student)

import pandas as pd

df = pd.DataFrame(students)
df.to_csv("Students.csv")