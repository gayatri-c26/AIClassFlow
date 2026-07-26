from scheduler.read_dataset import load_dataset
from scheduler.faculty_tracker import (
    create_faculty_tracker,
    is_faculty_available,
    book_faculty
)

data = load_dataset()

tracker = create_faculty_tracker(data["faculty"])

print(is_faculty_available(tracker, "F01", "Monday", "P1"))

book_faculty(tracker, "F01", "Monday", "P1", "SY-A")

print(is_faculty_available(tracker, "F01", "Monday", "P1"))

print(tracker["F01"]["Monday"])