class AcademicSystemError(Exception):
    """Base exception for the Student Academic Management System."""
    pass


class InvalidMarksError(AcademicSystemError):
    """Raised when marks are outside the valid range (0 - 100)."""
    def __init__(self, marks, message="Marks must be between 0 and 100."):
        self.marks = marks
        super().__init__(f"{message} Received: {marks}")


class InvalidAttendanceError(AcademicSystemError):
    """Raised when attendance values are invalid."""
    def __init__(self, message="Attended classes cannot exceed total classes or be negative."):
        super().__init__(message)


class RecordNotFoundError(AcademicSystemError):
    """Raised when a student or subject record is not found."""
    def __init__(self, identifier):
        super().__init__(f"No record found for identifier: '{identifier}'")


class DuplicateRecordError(AcademicSystemError):
    """Raised when attempting to add a duplicate roll number."""
    def __init__(self, roll_number):
        super().__init__(f"Student with Roll Number '{roll_number}' already exists.")


class FileStorageError(AcademicSystemError):
    """Raised when reading or writing to CSV/Text files fails."""
    pass