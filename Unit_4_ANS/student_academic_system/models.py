from abc import ABC, abstractmethod
from exceptions import InvalidMarksError, InvalidAttendanceError


class Person(ABC):
    """Abstract Base Class demonstrating Abstraction and Inheritance."""
    def __init__(self, name: str, department: str):
        self._name = name.strip()
        self._department = department.strip()

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str):
        if not value or not value.strip():
            raise ValueError("Name cannot be empty.")
        self._name = value.strip()

    @property
    def department(self) -> str:
        return self._department

    @department.setter
    def department(self, value: str):
        if not value or not value.strip():
            raise ValueError("Department cannot be empty.")
        self._department = value.strip()

    @abstractmethod
    def get_role(self) -> str:
        """Polymorphic method to be implemented by subclasses."""
        pass

    @abstractmethod
    def display_report(self) -> str:
        """Polymorphic method to generate formatted details."""
        pass


class Subject:
    """Represents an academic subject."""
    def __init__(self, code: str, title: str, max_marks: float = 100.0):
        self.code = code.upper().strip()
        self.title = title.strip()
        self.max_marks = max_marks

    def __str__(self) -> str:
        return f"{self.code} - {self.title} (Max: {self.max_marks})"


class Attendance:
    """Tracks subject-wise or overall attendance for a student."""
    def __init__(self, total_classes: int = 0, attended_classes: int = 0):
        if total_classes < 0 or attended_classes < 0 or attended_classes > total_classes:
            raise InvalidAttendanceError()
        self.total_classes = total_classes
        self.attended_classes = attended_classes

    def mark_attendance(self, present: bool):
        self.total_classes += 1
        if present:
            self.attended_classes += 1

    def calculate_percentage(self) -> float:
        if self.total_classes == 0:
            return 0.0
        return round((self.attended_classes / self.total_classes) * 100, 2)

    def __str__(self) -> str:
        return f"{self.attended_classes}/{self.total_classes} ({self.calculate_percentage()}%)"


class Examination:
    """Handles grade evaluation logic."""
    @staticmethod
    def compute_grade(average: float) -> str:
        if average >= 90:
            return "O (Outstanding)"
        elif average >= 80:
            return "A+ (Excellent)"
        elif average >= 70:
            return "A (Very Good)"
        elif average >= 60:
            return "B+ (Good)"
        elif average >= 50:
            return "B (Above Average)"
        elif average >= 40:
            return "P (Pass)"
        return "F (Fail)"


class Student(Person):
    """Student entity inheriting from Person with encapsulated marks and attendance."""
    def __init__(self, roll_number: str, name: str, department: str):
        super().__init__(name, department)
        self.__roll_number = roll_number.upper().strip()
        self.__marks: dict[str, float] = {}  # {subject_code: score}
        self.attendance = Attendance()

    @property
    def roll_number(self) -> str:
        return self.__roll_number

    @property
    def marks(self) -> dict[str, float]:
        # Return a shallow copy to preserve encapsulation
        return dict(self.__marks)

    def add_or_update_mark(self, subject_code: str, score: float):
        if not (0 <= score <= 100):
            raise InvalidMarksError(score)
        self.__marks[subject_code.upper().strip()] = float(score)

    def calculate_average(self) -> float:
        if not self.__marks:
            return 0.0
        return round(sum(self.__marks.values()) / len(self.__marks), 2)

    def get_grade(self) -> str:
        if not self.__marks:
            return "N/A"
        return Examination.compute_grade(self.calculate_average())

    def get_role(self) -> str:
        return "Student"

    def display_report(self) -> str:
        marks_str = (
            ", ".join(f"{subj}: {score}" for subj, score in self.__marks.items())
            if self.__marks
            else "No marks recorded"
        )
        avg = self.calculate_average()
        grade = self.get_grade()
        return (
            f"========================================\n"
            f"Role        : {self.get_role()}\n"
            f"Roll Number : {self.roll_number}\n"
            f"Name        : {self.name}\n"
            f"Department  : {self.department}\n"
            f"Marks       : {marks_str}\n"
            f"Average     : {avg}%\n"
            f"Grade       : {grade}\n"
            f"Attendance  : {self.attendance}\n"
            f"========================================"
        )