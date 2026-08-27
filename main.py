import csv
import os
name  = input("Enter Student full name:")
subjects = ["Maths","Science","English","History","Geography"]
marks = []
for subject in subjects:
    mark = int(input(f"Enter marks for {subject}: "))
    marks.append(mark)

total_marks = sum(marks)
average_marks = total_marks / len(subjects)
cgpa = min(average_marks / 10, 10)

if average_marks >= 90:
    grade = "A"
elif average_marks >= 80:
    grade = "B"
elif average_marks >= 70:
    grade = "C"
else:
    grade = "F"

results = "PASS" if average_marks >= 60 else "FAIL"



print(f"Student: {name}")
print(f"Total Marks: {total_marks}")
print(f"Average Marks: {average_marks:.2f}")
print(f"CGPA: {cgpa:.2f}")
print(f"Grade: {grade}")

print(f"Result: {results}")

file_name = "student_results.csv"
file_exists = os.path.isfile(file_name)

with open(file_name, mode='a', newline='') as file:
    writer = csv.writer(file)
    if not file_exists:
        writer.writerow(["Name", "Total Marks", "Average Marks", "CGPA", "Grade", "Result"])
    writer.writerow([name, total_marks, average_marks, cgpa, grade, results])
print(f"Results saved to student_results.csv")