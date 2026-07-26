from scheduler.read_dataset import load_dataset
from scheduler.room_tracker import *

data = load_dataset()

tracker = create_room_tracker(data["rooms"])

print(is_room_available(tracker, "R01", "Monday", "P1"))

book_room(tracker, "R01", "Monday", "P1", "SY-A")

print(is_room_available(tracker, "R01", "Monday", "P1"))

print(tracker["R01"]["Monday"])