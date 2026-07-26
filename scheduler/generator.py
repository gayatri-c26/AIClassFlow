from scheduler.read_dataset import load_dataset
from scheduler.timetable import create_empty_timetable
from scheduler.allocator import allocate_theory


def generate_timetable():

    # Load dataset
    data = load_dataset()

    divisions = data["divisions"]

    # Create empty timetables
    all_timetables = {}

    for _, row in divisions.iterrows():
        division = row["Division"]
        all_timetables[division] = create_empty_timetable(division)

    print("\n========== EMPTY TIMETABLE CREATED ==========\n")

    # Allocate theory lectures
    all_timetables = allocate_theory(
        data["subjects"],
        all_timetables
    )

    # Print only SY-A timetable
    print("\n========== SY-A TIMETABLE ==========\n")

    for day in all_timetables["SY-A"]:

        print(day)

        for slot, lecture in all_timetables["SY-A"][day].items():

            print(f"{slot} : {lecture}")

        print()


if __name__ == "__main__":
    generate_timetable()