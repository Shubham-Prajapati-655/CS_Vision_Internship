
# Student Result Management Program

# Accept number of students
num_students = int(input("Enter number of students: "))

# Accept marks in 5 subjects
for i in range(1, num_students + 1):

    print("\nStudent", i)

    name = input("Enter student name: ")

    marks = []

    for j in range(1, 6):
        mark = float(input(f"Enter marks for Subject {j}: "))
        marks.append(mark)

    # Calculate total and average
    total = sum(marks)
    average = total / 5

    # Determine pass or fail
    if all(mark >= 35 for mark in marks):
        result = "PASS"

        # Determine grade
        if average >= 90:
            grade = "A+"
        elif average >= 80:
            grade = "A"
        elif average >= 70:
            grade = "B"
        elif average >= 60:
            grade = "C"
        elif average >= 50:
            grade = "D"
        else:
            grade = "E"

    else:
        result = "FAIL"
        grade = "F"

    # Display result
    print("\nSTUDENT RESULT")
    print("Student Name:", name)
    print("Subject Marks:", marks)
    print("Total Marks:", total, "/ 500")
    print("Average Marks:", round(average, 2))
    print("Grade:", grade)
    print("Result:", result)
  

print("\nAll student records completed!")
