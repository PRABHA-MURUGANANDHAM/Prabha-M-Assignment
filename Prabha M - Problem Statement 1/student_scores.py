import matplotlib.pyplot as plt

student_scores = {
    "Alice": 85,
    "Bob": 72,
    "Charlie": 90,
    "Diana": 78
}

total = sum(student_scores.values())
average = total / len(student_scores)

print("Average Score:", average)

names = list(student_scores.keys())
scores = list(student_scores.values())

plt.bar(names, scores)
plt.xlabel("Students")
plt.ylabel("Scores")
plt.title("Student Test Scores")

plt.show()
