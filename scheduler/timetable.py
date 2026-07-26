DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]

SLOTS = [
    "P1",
    "P2",
    "P3",
    "P4",
    "P5",
    "P6",
    "P7"
]


def create_empty_timetable(division_name):
    timetable = {}

    for day in DAYS:
        timetable[day] = {}

        for slot in SLOTS:
            timetable[day][slot] = None

    return timetable