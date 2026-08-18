from pymongo import MongoClient


# ---------------- CONNECT TO MONGODB ----------------

client = MongoClient("mongodb://localhost:27017/")

# Create/Select Database
db = client["student_database"]

# Create/Select Collection
students = db["students"]
try:
    client.admin.command("ping")
    print("MongoDB connected successfully!")
except Exception as e:
    print("MongoDB connection failed:", e)


# ---------------- CALCULATE GRADE ----------------

def calculate_grade(percentage):

    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"


# ---------------- ADD STUDENT ----------------

def add_student():

    roll_no = int(input("Enter Roll Number: "))

    # Check if student already exists
    existing_student = students.find_one({"roll_no": roll_no})

    if existing_student:
        print("Student already exists!")
        return

    name = input("Enter Student Name: ")

    python_marks = float(input("Enter Python Marks: "))
    database_marks = float(input("Enter Database Marks: "))
    maths_marks = float(input("Enter Maths Marks: "))
    english_marks = float(input("Enter English Marks: "))

    total = (
        python_marks
        + database_marks
        + maths_marks
        + english_marks
    )

    percentage = total / 4

    grade = calculate_grade(percentage)

    student = {
        "roll_no": roll_no,
        "name": name,
        "marks": {
            "python": python_marks,
            "database": database_marks,
            "maths": maths_marks,
            "english": english_marks
        },
        "total": total,
        "percentage": percentage,
        "grade": grade
    }

    students.insert_one(student)

    print("\nStudent added successfully!")
    print("Total:", total)
    print("Percentage:", percentage)
    print("Grade:", grade)


# ---------------- DISPLAY STUDENTS ----------------

def display_students():

    student_list = students.find()

    print("\n========== ALL STUDENTS ==========")

    found = False

    for student in student_list:

        found = True

        print("\nRoll Number:", student["roll_no"])
        print("Name:", student["name"])

        print("Python:", student["marks"]["python"])
        print("Database:", student["marks"]["database"])
        print("Maths:", student["marks"]["maths"])
        print("English:", student["marks"]["english"])

        print("Total:", student["total"])
        print("Percentage:", student["percentage"])
        print("Grade:", student["grade"])

    if not found:
        print("No students found.")


# ---------------- SEARCH STUDENT ----------------

def search_student():

    roll_no = int(input("Enter Roll Number: "))

    student = students.find_one({"roll_no": roll_no})

    if student:

        print("\n========== STUDENT DETAILS ==========")

        print("Roll Number:", student["roll_no"])
        print("Name:", student["name"])

        print("Python:", student["marks"]["python"])
        print("Database:", student["marks"]["database"])
        print("Maths:", student["marks"]["maths"])
        print("English:", student["marks"]["english"])

        print("Total:", student["total"])
        print("Percentage:", student["percentage"])
        print("Grade:", student["grade"])

    else:
        print("Student not found!")


# ---------------- UPDATE STUDENT ----------------

def update_student():

    roll_no = int(input("Enter Roll Number: "))

    student = students.find_one({"roll_no": roll_no})

    if not student:
        print("Student not found!")
        return

    print("\nEnter new marks:")

    python_marks = float(input("Python: "))
    database_marks = float(input("Database: "))
    maths_marks = float(input("Maths: "))
    english_marks = float(input("English: "))

    total = (
        python_marks
        + database_marks
        + maths_marks
        + english_marks
    )

    percentage = total / 4

    grade = calculate_grade(percentage)

    students.update_one(
        {"roll_no": roll_no},
        {
            "$set": {
                "marks.python": python_marks,
                "marks.database": database_marks,
                "marks.maths": maths_marks,
                "marks.english": english_marks,
                "total": total,
                "percentage": percentage,
                "grade": grade
            }
        }
    )

    print("Student record updated successfully!")


# ---------------- DELETE STUDENT ----------------

def delete_student():

    roll_no = int(input("Enter Roll Number: "))

    result = students.delete_one({"roll_no": roll_no})

    if result.deleted_count > 0:
        print("Student deleted successfully!")
    else:
        print("Student not found!")


# ---------------- MAIN MENU ----------------

while True:

    print("\n======================================")
    print("    STUDENT GRADE MANAGEMENT SYSTEM")
    print("======================================")

    print("1. Add Student")
    print("2. Display All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        display_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")