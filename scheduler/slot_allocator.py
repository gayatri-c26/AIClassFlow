DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]

SLOTS = ["P1", "P2", "P3", "P4", "P5", "P6", "P7"]


def get_next_slot(timetable):

    for day in DAYS:

        for slot in SLOTS:

            if timetable[day][slot] is None:
                return day, slot

    return None, None