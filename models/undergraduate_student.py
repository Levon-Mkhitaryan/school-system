from models.student import Student

class UndergraduateStudent(Student):
    def __init__(self, student_id, name, year):
        super().__init__(student_id, name)
        self.__year = year

    @property
    def year(self):
        return self.__year

    @year.setter
    def year(self, value):
        if not isinstance(value, int):
            raise ValueError("Year must be an integer.")

        if value < 1 or value > 4:
            raise ValueError("Year must be between 1 and 4.")

        self.__year = value

    def to_dict(self):
        data = super().to_dict()
        data["student_type"] = "Undergraduate"
        data["year"] = self.__year
        return data

    @classmethod
    def from_dict(cls, data):
        student = cls(data["student_id"], data["name"], data["year"])

        student.grades.update(data.get("grades", {}))
        student.attendance.update(data.get("attendance", {}))

        return student

    def __str__(self):
        return (
            f"{super().__str__()}\n"
            f"Type: Undergraduate\n"
            f"Year: {self.__year}"
        )

    def __repr__(self):
        return (
            f"UndergraduateStudent("
            f"student_id='{self.student_id}', "
            f"name='{self.name}', "
            f"year={self.__year})"
        )