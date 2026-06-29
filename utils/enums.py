from enum import Enum

class StudentType(Enum):
    UNDERGRADUATE = "Undergraduate"
    GRADUATE = "Graduate"

class MenuOption(Enum):
    ADD_STUDENT = 1
    ADD_COURSE = 2
    ASSIGN_GRADE = 3
    ADD_ATTENDANCE = 4
    SEARCH_STUDENT = 5
    FILTER_STUDENTS = 6
    SHOW_GPA = 7
    SHOW_TOP_THREE = 8
    EXPORT_REPORT = 9
    SAVE_DATA = 10
    LOAD_DATA = 11
    EXIT = 0