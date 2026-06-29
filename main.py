from models.course import Course
from models.graduate_student import GraduateStudent
from models.undergraduate_student import UndergraduateStudent
from services.school_service import SchoolService


def main():
    school = SchoolService()
    data_path = "data/school.json"

    try:
        school.load(data_path)
    except Exception as error:
        print(error)

    while True:
        print("\nSCHOOL MANAGEMENT SYSTEM")
        print("1. Add Student")
        print("2. Add Course")
        print("3. Enroll Student In Course")
        print("4. Assign Grade")
        print("5. Mark Attendance")
        print("6. Search Student")
        print("7. Filter Students")
        print("8. Show Student GPA")
        print("9. Show Top 3 Students")
        print("10. Export Report")
        print("11. Save Data")
        print("12. Load Data")
        print("0. Exit")

        try:
            choice = int(input("Choose: "))
        except ValueError:
            print("Invalid choice.")
            continue

        try:
            if choice == 1:
                student_type = input("Student type (undergraduate/graduate): ").strip().lower()
                student_id = input("Student ID: ").strip()
                name = input("Student name: ").strip()

                if student_type == "undergraduate":
                    year = int(input("Year: "))
                    student = UndergraduateStudent(student_id, name, year)

                elif student_type == "graduate":
                    topic = input("Research topic: ").strip()
                    student = GraduateStudent(student_id, name, topic)

                else:
                    print("Invalid student type.")
                    continue

                school.add_student(student)
                print("Student added successfully.")

            elif choice == 2:
                code = input("Course code: ").strip()
                name = input("Course name: ").strip()
                credits = int(input("Credits: "))
                course = Course(code, name, credits)

                school.add_course(course)

                print("Course added successfully.")

            elif choice == 3:
                student_id = input("Student ID: ").strip()
                course_code = input("Course code: ").strip()
                school.enroll_student_in_course(student_id, course_code)

                print("Student enrolled successfully.")

            elif choice == 4:
                student_id = input("Student ID: ").strip()
                course_code = input("Course code: ").strip()
                grade = float(input("Grade: "))
                school.assign_grade(student_id, course_code, grade)

                print("Grade assigned successfully.")

            elif choice == 5:
                student_id = input("Student ID: ").strip()
                course_code = input("Course code: ").strip()
                attendance = int(input("Attendance: "))
                school.mark_attendance(student_id, course_code, attendance)

                print("Attendance updated successfully.")

            elif choice == 6:
                student_id = input("Student ID: ").strip()
                student = school.search_student(student_id)

                if student is None:
                    print("Student not found.")
                else:
                    print(student)

            elif choice == 7:
                minimum_gpa = float(input("Minimum GPA: "))
                students = school.filter_students(minimum_gpa)

                if not students:
                    print("No students found.")
                else:
                    for student in students:
                        print(student)
                        print("-" * 40)

            elif choice == 8:
                student_id = input("Student ID: ").strip()
                student = school.search_student(student_id)

                if student is None:
                    print("Student not found.")
                else:
                    print(f"GPA: {student.calculate_gpa():.2f}")
            elif choice == 9:
                students = school.show_top_three_students()
                if not students:
                    print("No students found.")
                else:
                    print("\nTop 3 Students\n")
                    for index, student in enumerate(students, start=1):
                        print(
                            f"{index}. "
                            f"{student.name} "
                            f"({student.student_id}) - "
                            f"GPA: {student.calculate_gpa():.2f}"
                        )

            elif choice == 10:
                school.export_report("reports/report.txt")
                print("Report exported successfully.")
            elif choice == 11:
                school.save(data_path)
                print("Data saved successfully.")
            elif choice == 12:
                school.load(data_path)
                print("Data loaded successfully.")
            elif choice == 0:
                school.save(data_path)
                print("Goodbye!")
                break
            else:
                print("Invalid option.")

        except Exception as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()