DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]

SLOTS = ["P1", "P2", "P3", "P4", "P5", "P6", "P7"]


def create_faculty_tracker(faculty_df):

    tracker = {}

    for _, row in faculty_df.iterrows():

        faculty = row["Faculty_ID"]

        tracker[faculty] = {}

        for day in DAYS:

            tracker[faculty][day] = {}

            for slot in SLOTS:

                tracker[faculty][day][slot] = None

    return tracker


def is_faculty_available(tracker, faculty, day, slot):

    return tracker[faculty][day][slot] is None


def book_faculty(tracker, faculty, day, slot, division):

    tracker[faculty][day][slot] = division