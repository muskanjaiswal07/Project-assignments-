# student_grade_manager.py

students = {}   # Dictionary to store student name & marks

# Function 1: Add student
def add_student():
    name = input("Enter student name: ")
    if name in students:
        print("Student already exists!")
    else:
        students[name] = []
        print(f"Student '{name}' added successfully.")

# Function 2: Add marks for a student
def add_marks():
    name = input("Enter student name: ")
    if name not in students:
        print("Student not found!")
        return
    
    mark = float(input("Enter mark (0-100): "))
    students[name].append(mark)
    print("Mark added successfully.")

# Function 3: Calculate grade
def calculate_grade(marks):
    if not marks:
        return "N/A"

    avg = sum(marks) / len(marks)

    if avg >= 80:
        return "A"
    elif avg >= 60:
        return "B"
    elif avg >= 45:
        return "C"
    elif avg >= 35:
        return "D"
    else:
        return "F"

# Function 4: Display report
def display_report():
    if not students:
        print("No student data available.")
        return
    
    for name, marks in students.items():
        grade = calculate_grade(marks)
        print("\n--- Student Report ---")
        print(f"Name : {name}")
        print(f"Marks: {marks}")
        print(f"Grade: {grade}")
        print("----------------------")

# Compulsory main function
def main():
    while True:
        print("\n===== Student Grade Manager =====")
        print("1. Add Student")
        print("2. Add Marks")
        print("3. Display Report")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            add_marks()
        elif choice == "3":
            display_report()
        elif choice == "4":
            print("Exiting program...")
            break
        else:
            print("Invalid choice! Please try again.")

# Run the main function
if _name_ == "_main_":
    main()
