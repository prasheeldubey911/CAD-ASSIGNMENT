marks = {
    "math": 90,
    "english": 85,
    "science": 88
}


for subject, score in marks.items():
    print(subject, ":", score)


marks["computer"] = 95

marks.pop("english")

print(marks)