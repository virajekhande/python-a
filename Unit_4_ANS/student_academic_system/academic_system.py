from models import Student, Subject
from storage import FileStorageManager
from exceptions import RecordNotFoundError, DuplicateRecordError


class AcademicSystem:
    """Controller class coordinating Student, Subject, Marks, Attendance, and Storage."""
    def __init__(self, data_dir: str = "data"):
        self.storage = FileStorageManager(data_dir)
        self.students: dict[str, Student] = self.storage.load_all()
        self.subjects: dict[str, Subject] = {
            "CS101": Subject("CS101", "Object-Oriented Programming"),
            "CS102": Subject("CS102", "Data Structures"),
            "MA101": Subject("MA101", "Discrete Mathematics"),
        }

    # --- Student Management ---
    def add_student(self, roll_number: str, name: str, department: str) -> Student:
        roll = roll_number.upper().strip()
        if roll in self.students:
            raise DuplicateRecordError(roll)
        student = Student(roll, name, department)
        self.students[roll] = student
        self.storage.save_all(self.students)
        return student

    def search_student(self, roll_number: str) -> Student:
        roll = roll_number.upper().strip()
        if roll not in self.students:
            raise RecordNotFoundError(roll)
        return self.students[roll]

    def update_student(self, roll_number: str, name: str = None, department: str = None) -> Student:
        student = self.search_student(roll_number)
        if name:
            student.name = name
        if department:
            student.department = department
        self.storage.save_all(self.students)
        return student

    def delete_student(self, roll_number: str):
        roll = roll_number.upper().strip()
        if roll not in self.students:
            raise RecordNotFoundError(roll)
        del self.students[roll]
        self.storage.save_all(self.students)

    # --- Marks Management ---
    def enter_marks(self, roll_number: str, subject_code: str, marks: float):
        student = self.search_student(roll_number)
        student.add_or_update_mark(subject_code, marks)
        self.storage.save_all(self.students)

    # --- Attendance Management ---
    def record_attendance(self, roll_number: str, present: bool):
        student = self.search_student(roll_number)
        student.attendance.mark_attendance(present)
        self.storage.save_all(self.students)

    # --- Reporting ---
    def generate_text_report(self) -> str:
        return self.storage.export_text_report(self.students)