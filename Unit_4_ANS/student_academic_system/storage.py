import csv
import os
from models import Student, Attendance
from exceptions import FileStorageError


class FileStorageManager:
    """Manages persistence using CSV files and plain text report exports."""
    def __init__(self, data_dir: str = "data"):
        self.data_dir = data_dir
        os.makedirs(self.data_dir, exist_ok=True)
        self.students_file = os.path.join(self.data_dir, "students.csv")
        self.marks_file = os.path.join(self.data_dir, "marks.csv")
        self.attendance_file = os.path.join(self.data_dir, "attendance.csv")
        self.report_txt_file = os.path.join(self.data_dir, "academic_report.txt")

    def save_all(self, students: dict[str, Student]):
        """Persists student profiles, marks, and attendance into separate CSV files."""
        try:
            # 1. Save student basic records
            with open(self.students_file, mode="w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(["roll_number", "name", "department"])
                for s in students.values():
                    writer.writerow([s.roll_number, s.name, s.department])

            # 2. Save marks records
            with open(self.marks_file, mode="w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(["roll_number", "subject_code", "marks"])
                for s in students.values():
                    for subj, score in s.marks.items():
                        writer.writerow([s.roll_number, subj, score])

            # 3. Save attendance records
            with open(self.attendance_file, mode="w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(["roll_number", "total_classes", "attended_classes"])
                for s in students.values():
                    writer.writerow([
                        s.roll_number,
                        s.attendance.total_classes,
                        s.attendance.attended_classes
                    ])
        except OSError as e:
            raise FileStorageError(f"Failed to save data to CSV files: {e}")

    def load_all(self) -> dict[str, Student]:
        """Loads student records, marks, and attendance from CSV files."""
        students: dict[str, Student] = {}
        if not os.path.exists(self.students_file):
            return students

        try:
            # 1. Load students
            with open(self.students_file, mode="r", newline="", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    roll = row["roll_number"]
                    students[roll] = Student(roll, row["name"], row["department"])

            # 2. Load marks
            if os.path.exists(self.marks_file):
                with open(self.marks_file, mode="r", newline="", encoding="utf-8") as f:
                    reader = csv.DictReader(f)
                    for row in reader:
                        roll = row["roll_number"]
                        if roll in students:
                            students[roll].add_or_update_mark(
                                row["subject_code"], float(row["marks"])
                            )

            # 3. Load attendance
            if os.path.exists(self.attendance_file):
                with open(self.attendance_file, mode="r", newline="", encoding="utf-8") as f:
                    reader = csv.DictReader(f)
                    for row in reader:
                        roll = row["roll_number"]
                        if roll in students:
                            students[roll].attendance = Attendance(
                                int(row["total_classes"]),
                                int(row["attended_classes"])
                            )
            return students
        except (OSError, KeyError, ValueError) as e:
            raise FileStorageError(f"Error loading records from CSV: {e}")

    def export_text_report(self, students: dict[str, Student]) -> str:
        """Generates a formatted plain-text report of all students."""
        try:
            with open(self.report_txt_file, mode="w", encoding="utf-8") as f:
                f.write("STUDENT ACADEMIC MANAGEMENT SYSTEM - CONSOLIDATED REPORT\n\n")
                if not students:
                    f.write("No student records available.\n")
                else:
                    for student in students.values():
                        f.write(student.display_report() + "\n\n")
            return self.report_txt_file
        except OSError as e:
            raise FileStorageError(f"Failed to export text report: {e}")