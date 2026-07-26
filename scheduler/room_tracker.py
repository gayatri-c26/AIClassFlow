DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]

SLOTS = ["P1", "P2", "P3", "P4", "P5", "P6", "P7"]


def create_room_tracker(room_df):

    tracker = {}

    for _, row in room_df.iterrows():

        room = row["Room_ID"]

        tracker[room] = {}

        for day in DAYS:

            tracker[room][day] = {}

            for slot in SLOTS:

                tracker[room][day][slot] = None

    return tracker


def is_room_available(tracker, room, day, slot):

    return tracker[room][day][slot] is None


def book_room(tracker, room, day, slot, division):

    tracker[room][day][slot] = division