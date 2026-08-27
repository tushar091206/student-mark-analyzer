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

# CGPA Calculation
def get_grade_points(grade):
    grade_points_map = {
        "A+": 4.0,
        "A": 4.0,
        "B": 3.0,
        "C": 2.0,
        "F": 0.0
    }
    return grade_points_map.get(grade, 0.0)
    
grade_points_list = []
for mark in marks:
    if mark >= 90:
        gp = 4.0
    elif mark >= 80:
        gp = 4.0
    elif mark >= 70:
        gp = 3.0
    elif mark >= 60:
        gp = 2.0
    else:
        gp = 0.0
    grade_points_list.append(gp)

# Calculate CGPA (assume equal credit hours for all subjects)
cgpa = sum(grade_points_list) / len(grade_points_list)
cgpa = round(cgpa, 2)
print(f"Student Name: {name}")
print(f"Total Marks: {total}")
print(f"Average Marks: {average}")
print(f"Grade: {grade}")
print(f"CGPA: {cgpa}")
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
            "CGPA",
            "Result"])
    writer.writerow([
        name,
        total,
        average,
        grade,
        cgpa,
        result])
print("\nResults saved to student_results.csv")