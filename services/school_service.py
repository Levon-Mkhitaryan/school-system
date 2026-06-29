from models.gradebook import GradeBook
from services.save_service import SaveService
from models.course import Course
from models.undergraduate_student import UndergraduateStudent
from models.graduate_student import GraduateStudent
from models.student import Student

class SchoolService:
    total_students = 0
    average_gpa = 0

    def __init__(self):
        self.__students = []
        self.__courses = []
        self.__gradebook = GradeBook()

    @property
    def students(self):
        return self.__students

    @property
    def courses(self):
        return self.__courses

    @property
    def gradebook(self):
        return self.__gradebook

    def add_student(self, student):
        for current_student in self.__students:
            if current_student.student_id == student.student_id:
                raise ValueError("Student already exists.")

        self.__students.append(student)
        self.__gradebook.add_student(student)
        SchoolService.total_students += 1

    def add_course(self, course):
        for current_course in self.__courses:
            if current_course.course_code == course.course_code:
                raise ValueError("Course already exists.")

        self.__courses.append(course)

    def enroll_student_in_course(self, student_id, course_code):
        student = self.search_student(student_id)
        course = self.get_course(course_code)

        if student is None:
            raise ValueError("Student not found.")

        if course is None:
            raise ValueError("Course not found.")

        if course not in student.courses:
            student.add_course(course)

    def assign_grade(self, student_id, course_code, grade):
        student = self.search_student(student_id)

        if student is None:
            raise ValueError("Student not found.")

        if self.get_course(course_code) is None:
            raise ValueError("Course not found.")

        if course_code not in [course.course_code for course in student.courses]:
            raise ValueError("Student is not enrolled in this course.")

        student.add_grade(course_code, grade)
        self.__gradebook.assign_grade(student_id, course_code, grade)
        SchoolService.average_gpa = self.__gradebook.calculate_average_gpa()

    def mark_attendance(self, student_id, course_code, count=1):
        student = self.search_student(student_id)

        if student is None:
            raise ValueError("Student not found.")

        if self.get_course(course_code) is None:
            raise ValueError("Course not found.")

        student.mark_attendance(course_code, count)

    def search_student(self, student_id):
        for student in self.__students:
            if student.student_id == student_id:
                return student

        return None

    def get_course(self, course_code):
        for course in self.__courses:
            if course.course_code == course_code:
                return course

        return None

    def filter_students(self, minimum_gpa=0):
        return [student for student in self.__students if student.calculate_gpa() >= minimum_gpa]

    def calculate_average_gpa(self):
        SchoolService.average_gpa = self.__gradebook.calculate_average_gpa()
        return SchoolService.average_gpa

    def show_top_three_students(self):
        return self.__gradebook.get_top_three_students()

    def export_report(self, path):
        with open(path, "w", encoding="utf-8") as file:
            file.write("SCHOOL REPORT\n\n")

            for student in self.__students:
                file.write(f"{student}\n")
                file.write("Courses:\n")

                for course in student.courses:
                    grade = student.get_grade(course.course_code)

                    file.write(
                        f"  {course.course_code} - "
                        f"{course.name} - "
                        f"Grade: {grade}\n"
                    )

                file.write(f"GPA: {student.calculate_gpa():.2f}\n")
                file.write(f"Attendance: {student.attendance}\n")
                file.write("-" * 40)
                file.write("\n")

    def save(self, path):
        data = {
            "students": [student.to_dict() for student in self.__students],
            "courses": [course.to_dict() for course in self.__courses]
        }

        SaveService.save(path, data)

    def load(self, path):
        data = SaveService.load(path)

        if not data:
            return

        self.__students.clear()
        self.__courses.clear()
        self.__gradebook = GradeBook()

        for course_data in data.get("courses", []):
            course = Course.from_dict(course_data)
            self.__courses.append(course)

        for student_data in data.get("students", []):
            student_type = student_data.get("student_type")

            if student_type == "Undergraduate":
                student = UndergraduateStudent.from_dict(student_data)
            elif student_type == "Graduate":
                student = GraduateStudent.from_dict(student_data)
            else:
                student = Student.from_dict(student_data)

            for course_code in student_data.get("courses", []):
                course = self.get_course(course_code)

                if course is not None:
                    student.add_course(course)

            self.__students.append(student)
            self.__gradebook.add_student(student)

        SchoolService.total_students = len(self.__students)
        SchoolService.average_gpa = self.__gradebook.calculate_average_gpa()

    def __str__(self):
        return (
            f"Students: {len(self.__students)}\n"
            f"Courses: {len(self.__courses)}\n"
            f"Average GPA: {SchoolService.average_gpa:.2f}"
        )

    def __repr__(self):
        return (
            f"SchoolService("
            f"students={len(self.__students)}, "
            f"courses={len(self.__courses)})"
        )