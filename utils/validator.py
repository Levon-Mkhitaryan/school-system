class Validator:
    @staticmethod
    def validate_student_id(student_id):
        if not isinstance(student_id, str):
            raise ValueError("Student ID must be a string.")
        if not student_id.strip():
            raise ValueError("Student ID cannot be empty.")
        return True
    
    @staticmethod
    def validate_name(name):
        if not isinstance(name, str):
            raise ValueError("Name must be a string.")
        if not name.strip():
            raise ValueError("Name cannot be empty.")
        return True
    
    @staticmethod
    def validate_course_code(course_code):
        if not isinstance(course_code, str):
            raise ValueError("Course code must be string.")
        if not course_code.strip():
            raise ValueError("Course code cannot be empty.")
        return True
       
    @staticmethod
    def validate_credits(credits):
        if not isinstance(credits, int):
            raise ValueError("Credits must be an integer.")
        if credits <= 0:
            raise ValueError("Credits must be greater than zero.")
        return True
    
    @staticmethod
    def validate_grade(grade):
        if not isinstance(grade, (int, float)):
            raise ValueError("Grade must be numeric.")
        if grade < 0 or grade > 100:
            raise ValueError("Grade must be between 0 and 100.")
        return True
    
    @staticmethod
    def validate_attendance(attendance):
        if not isinstance(attendance, int):
            raise ValueError("Attendance must be an integer.")
        if attendance < 0:
            raise ValueError("Attendance cannot be negative.")
        return True