import random

DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
SLOTS = ["P1", "P2", "P3", "P4", "P5", "P6", "P7"]


def allocate_theory(subjects_df, timetables):

    for _, subject in subjects_df.iterrows():

        division = subject["Division"]
        subject_name = subject["Subject_Name"]
        faculty = subject["Faculty_ID"]
        hours = int(subject["Theory_Hours"])

        while hours > 0:

            day = random.choice(DAYS)
            slot = random.choice(SLOTS)

            if timetables[division][day][slot] is None:

                timetables[division][day][slot] = {
                    "Subject": subject_name,
                    "Faculty": faculty
                }

                hours -= 1

    return timetables