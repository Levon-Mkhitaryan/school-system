from models.student import Student

class GraduateStudent(Student):
    def __init__(self, student_id, name, research_topic):
        super().__init__(student_id, name)
        self.__research_topic = research_topic

    @property
    def research_topic(self):
        return self.__research_topic

    @research_topic.setter
    def research_topic(self, value):
        if not isinstance(value, str):
            raise ValueError("Research topic must be a string.")

        if not value.strip():
            raise ValueError("Research topic cannot be empty.")

        self.__research_topic = value

    def to_dict(self):
        data = super().to_dict()
        data["student_type"] = "Graduate"
        data["research_topic"] = self.__research_topic
        return data

    @classmethod
    def from_dict(cls, data):
        student = cls(data["student_id"], data["name"], data["research_topic"])

        student.grades.update(data.get("grades", {}))
        student.attendance.update(data.get("attendance", {}))

        return student

    def __str__(self):
        return (
            f"{super().__str__()}\n"
            f"Type: Graduate\n"
            f"Research Topic: {self.__research_topic}"
        )

    def __repr__(self):
        return (
            f"GraduateStudent("
            f"student_id='{self.student_id}', "
            f"name='{self.name}', "
            f"research_topic='{self.__research_topic}')"
        )