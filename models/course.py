from utils.validator import Validator

class Course:
    def __init__(self, course_code, name, credits):
        Validator.validate_course_code(course_code)
        Validator.validate_name(name)
        Validator.validate_credits(credits)

        self.__course_code = course_code
        self.__name = name
        self.__credits = credits

    @property
    def course_code(self):
        return self.__course_code
    
    @course_code.setter
    def course_code(self, value):
        Validator.validate_course_code(value)
        self.__course_code = value

    @property
    def name(self):
        return self.__name
    
    @name.setter
    def name(self, value):
        Validator.validate_name(value)
        self.__name = value

    @property
    def credits(self):
        return self.__credits
    
    @credits.setter
    def credits(self, value):
        Validator.validate_credits(value)
        self.__credits = value

    def to_dict(self):
        return {
            "course_code": self.__course_code,
            "name": self.__name,
            "credits": self.__credits
        }
    
    @classmethod
    def from_dict(cls, data):
        return cls(data["course_code"], data["name"], data["credits"])
    
    def __str__(self):
        return (
            f"Course Code: {self.__course_code}\n"
            f"Course Name: {self.__name}\n"
            f"Credits: {self.__credits}"
        )
    
    def __repr__(self):
        return (
            f"Course(course_code='{self.__course_code}', "
            f"name='{self.__name}', "
            f"credits={self.__credits})"
        )