import csv
import os
print("=" * 50)
print("      STUDENT RESULT MANAGEMENT SYSTEM")
print("=" * 50)

print("1. Add Student")
print("2. View Students")
print("3. Search Student")
print("4. Exit")

choice = input("Enter your choice: ")


print("You selected:", choice)
if choice == "1":
    print("\nAdd Student")

    name = input("Enter Student Name: ")
    roll = input("Enter Roll Number: ")

    python_marks = int(input("Enter Python Marks: "))
    c_marks = int(input("Enter C Marks: "))
    java_marks = int(input("Enter Java Marks: "))

    total = python_marks + c_marks + java_marks
    average = total / 3
    print("Average = ",average)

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
        grade = "Fail"

    print("Grade :", grade)

    # Check whether students.csv already exists
    file_exists = os.path.isfile("students.csv")

    # Open the CSV file in append mode
    with open("students.csv", "a", newline="") as file:

        writer = csv.writer(file)

        # Write the header only once
        if not file_exists:
            writer.writerow([
                "Name",
                "Roll Number",
                "Python",
                "C",
                "Java",
                "Total",
                "Average",
                "Grade"
            ])

    # Write the student's data
        writer.writerow([
            name,
            roll,
            python_marks,
            c_marks,
            java_marks,
            total,
            round(average, 2),
            grade
        ])

    print("\nStudent record saved successfully!")

elif choice == "2":

    print("\nAll Students")
    print("-" * 80)

    with open("students.csv", "r") as file:

        reader = csv.reader(file)

        for row in reader:
            print("{:<15} {:<10} {:<8} {:<8} {:<8} {:<8} {:<10} {:<8}".format(*row))

elif choice == "3":

    search_roll = input("Enter Roll Number: ")

    found = False

    with open("students.csv", "r") as file:

        reader = csv.reader(file)

        for row in reader:

            # Skip the header row if present
            if row[0] == "Name":
                continue

            if row[1] == search_roll:

                print("\nStudent Found")
                print("-" * 30)
                print("Name     :", row[0])
                print("Roll No  :", row[1])
                print("Python   :", row[2])
                print("C        :", row[3])
                print("Java     :", row[4])
                print("Total    :", row[5])
                print("Average  :", row[6])
                print("Grade    :", row[7])

                found = True
                break

    if not found:
        print("Student not found.")

elif choice == "4":
    print("Thank you for using Student Result Management System!")

else:
    print("This option is under development.")