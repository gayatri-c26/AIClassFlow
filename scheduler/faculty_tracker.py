from scheduler.slot_allocator import DAYS, SLOTS


class FacultyTracker:

    def __init__(self):

        self.tracker = {}

        for day in DAYS:

            self.tracker[day] = {}

            for slot in SLOTS:

                self.tracker[day][slot] = []

    def is_available(self, faculty, day, slot):

        return faculty not in self.tracker[day][slot]

    def occupy(self, faculty, day, slot):

        self.tracker[day][slot].append(faculty)