from scheduler.read_dataset import load_dataset
from scheduler.timetable import create_empty_timetable
from scheduler.slot_allocator import get_next_slot
from scheduler.faculty_tracker import FacultyTracker


class SchedulerEngine:

    def __init__(self):

        self.data = load_dataset()

        self.timetables = {}

        self.faculty_tracker = FacultyTracker()

        self.create_all_timetables()

    def create_all_timetables(self):

        divisions = self.data["divisions"]

        for _, row in divisions.iterrows():

            division = row["Division"]

            self.timetables[division] = create_empty_timetable(division)

    def show_summary(self):

        print("\n========== AIClassFlow Scheduler ==========\n")

        print("Faculty      :", len(self.data["faculty"]))
        print("Subjects     :", len(self.data["subjects"]))
        print("Divisions    :", len(self.data["divisions"]))
        print("Rooms        :", len(self.data["rooms"]))
        print("Labs         :", len(self.data["labs"]))

        print("\nTimetables Created:")

        for division in self.timetables:
            print("✔", division)

    def allocate_theory(self):

        subjects = self.data["subjects"]

        for _, row in subjects.iterrows():

            theory_hours = int(row["Theory_Hours"])

            if theory_hours == 0:
                continue

            division = row["Division"]
            faculty = row["Faculty_ID"]

            timetable = self.timetables[division]

            lectures_allocated = 0

            while lectures_allocated < theory_hours:

                day, slot = get_next_slot(timetable)

                if day is None:
                    print(f"No free slot left for {division}")
                    break

                if self.faculty_tracker.is_available(faculty, day, slot):

                    timetable[day][slot] = {
                        "Subject": row["Subject_Name"],
                        "Faculty": faculty
                    }

                    self.faculty_tracker.occupy(faculty, day, slot)

                    lectures_allocated += 1

                else:
                    break

    def generate(self):

        self.allocate_theory()