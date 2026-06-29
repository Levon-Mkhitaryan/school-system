from utils.validator import Validator

class Student:
    def __init__(self, student_id, name):
        Validator.validate_student_id(student_id)
        Validator.validate_name(name)

        self.__student_id = student_id
        self.__name = name
        self.__courses = []
        self.__grades = {}
        self.__attendance = {}

    @property
    def student_id(self):
        return self.__student_id
    
    @student_id.setter
    def student_id(self, value):
        Validator.validate_student_id(value)
        self.__student_id = value

    @property
    def name(self):
        return self.__name
    
    @name.setter
    def name(self, value):
        Validator.validate_name(value)
        self.__name = value

    @property
    def courses(self):
        return self.__courses
    
    @property
    def grades(self):
        return self.__grades
    
    @property
    def attendance(self):
        return self.__attendance
    
    def add_course(self, course):
        self.__courses.append(course)

    def add_grade(self, course_code, grade):
        Validator.validate_grade(grade)
        self.__grades[course_code] = grade

    def get_grade(self, course_code):
        return self.__grades.get(course_code)
    
    def mark_attendance(self, course_code, count=1):
        Validator.validate_attendance(count)
        self.__attendance[course_code] = self.__attendance.get(course_code, 0) + count
    
    def calculate_gpa(self):
        if not self.__grades:
            return 0
        return sum(self.__grades.values()) / len(self.__grades)
    
    def to_dict(self):
        return {
            "student_id": self.__student_id,
            "name": self.__name,
            "courses": [course.course_code for course in self.__courses],
            "grades": self.__grades,
            "attendance": self.__attendance
        }
    
    @classmethod
    def from_string(cls, text):
        student_id, name = text.split(",")
        return cls(student_id.strip(), name.strip())

    @classmethod
    def from_dict(cls, data):
        student = cls(data["student_id"], data["name"])
        student._Student__grades = data.get("grades", {})
        student._Student__attendance = data.get("attendance", {})

        return student
    
    def __str__(self):
        return (
            f"Student ID: {self.__student_id}\n"
            f"Name: {self.__name}\n"
            f"Courses: {len(self.__courses)}\n"
            f"GPA: {self.calculate_gpa():.2f}"
        )

    def __repr__(self):
        return (
            f"Student(student_id='{self.__student_id}', "
            f"name='{self.__name}')"
        )