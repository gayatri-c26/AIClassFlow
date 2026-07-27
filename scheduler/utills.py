from scheduler.slot_allocator import DAYS, SLOTS


def find_available_slot(timetable, faculty_tracker, faculty_id):

    for day in DAYS:

        for slot in SLOTS:

            if timetable[day][slot] is None:

                if faculty_tracker.is_available(faculty_id, day, slot):
                    return day, slot

    return None, None