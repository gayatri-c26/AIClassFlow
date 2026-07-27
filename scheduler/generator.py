from scheduler.scheduler_engine import SchedulerEngine


def main():

    engine = SchedulerEngine()

    engine.show_summary()

    engine.generate()

    for division in engine.timetables:

        print("\n====================================")
        print("TIMETABLE :", division)
        print("====================================")

        timetable = engine.timetables[division]

        for day in timetable:

            print(f"\n{day}")

            for slot in timetable[day]:

                print(slot, ":", timetable[day][slot])


if __name__ == "__main__":
    main()