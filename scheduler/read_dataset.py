import pandas as pd

FILE_PATH = "data/AIClassFlow_Dataset.xlsx"

def load_dataset():
    excel = pd.ExcelFile(FILE_PATH)

    faculty = pd.read_excel(FILE_PATH, sheet_name="Faculty")
    subjects = pd.read_excel(FILE_PATH, sheet_name="Subjects")
    divisions = pd.read_excel(FILE_PATH, sheet_name="Divisions")
    rooms = pd.read_excel(FILE_PATH, sheet_name="Rooms")
    labs = pd.read_excel(FILE_PATH, sheet_name="Labs")
    activities = pd.read_excel(FILE_PATH, sheet_name="Activities")
    constraints = pd.read_excel(FILE_PATH, sheet_name="Constraints")
    timeslots = pd.read_excel(FILE_PATH, sheet_name="TimeSlots")

    print("========== AIClassFlow ==========")
    print(f"Faculty      : {len(faculty)}")
    print(f"Subjects     : {len(subjects)}")
    print(f"Divisions    : {len(divisions)}")
    print(f"Rooms        : {len(rooms)}")
    print(f"Labs         : {len(labs)}")
    print(f"Activities   : {len(activities)}")
    print(f"Constraints  : {len(constraints)}")
    print(f"TimeSlots    : {len(timeslots)}")
    print("=================================")

    return {
        "faculty": faculty,
        "subjects": subjects,
        "divisions": divisions,
        "rooms": rooms,
        "labs": labs,
        "activities": activities,
        "constraints": constraints,
        "timeslots": timeslots,
    }

if __name__ == "__main__":
    load_dataset()