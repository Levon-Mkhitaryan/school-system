class GradeBook:
    def __init__(self):
        self.__students = []

    @property
    def students(self):
        return self.__students

    def add_student(self, student):
        if student not in self.__students:
            self.__students.append(student)

    def remove_student(self, student):
        if student in self.__students:
            self.__students.remove(student)

    def assign_grade(self, student_id, course_code, grade):
        for student in self.__students:
            if student.student_id == student_id:
                student.add_grade(course_code, grade)
                return True

        return False

    def get_student_grades(self, student_id):
        for student in self.__students:
            if student.student_id == student_id:
                return student.grades

        return {}

    def calculate_student_gpa(self, student_id):
        for student in self.__students:
            if student.student_id == student_id:
                return student.calculate_gpa()

        return 0

    def calculate_average_gpa(self):
        if not self.__students:
            return 0

        total = sum(student.calculate_gpa() for student in self.__students)
        return total / len(self.__students)

    def get_top_three_students(self):
        return sorted(self.__students, key=lambda student: student.calculate_gpa(), reverse=True)[:3]

    def __str__(self):
        return f"GradeBook(Students: {len(self.__students)})"

    def __repr__(self):
        return f"GradeBook(students={len(self.__students)})"