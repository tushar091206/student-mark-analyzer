import csv
import os


name =input("Enter your student name: ")
subjects = ["Maths", "Science", "English", "History", "Geography"]
marks = []
for subject in subjects:
    mark=float(input(f"Enter marks for {subject}: "))
    marks.append(mark)

total=sum(marks)
average=total/len(marks)
if average >= 90:
    grade = "A+"
elif average >= 80:
    grade = "A"
elif average >= 70:
    grade = "B"
elif average >= 60:
    grade = "C"
else:
    grade = "F"
result="PASS" if average >= 50 else "FAIL"
print(f"Student Name: {name}")
print(f"Total Marks: {total}")
print(f"Average Marks: {average}")
print(f"Grade: {grade}")
print(f"Result: {result}")

filename = "student_results.csv"
file_exists = os.path.isfile(filename)
with open(filename,'a', newline='') as file:
    writer = csv.writer(file)
    if not file_exists:
        writer.writerow([
            "Name",
            "Total Marks",
            "Average Marks",
            "Grade",
            "Result"])
    writer.writerow([
        name,
        total,
        average,
        grade,
        result])
print("\nResults saved to student_results.csv")