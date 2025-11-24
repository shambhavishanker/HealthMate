from helpers import get_text
import profile
import physical
import wellness
import mental
import firstaid

def main():
    p = {}
    print("HealthMate - Personal Wellness Assistant")

    while 1:
        print()
        print("Main Menu")
        print("1 - Make profile")
        print("2 - Wellness dashboard") 
        print("3 - Exit")
        c = input("pick(1/2/3): ")

        if c == "1":
            p = profile.create_profile()
            print("Created profile for", p["Name"])

        elif c == "2":
            if not p:
                print("need profile first")
                continue

            print()
            print("options for", p["Name"])
            print("1 - body check (BMI and Symptoms)")
            print("2 - wellness score")
            print("3 - mood")
            print("4 - first aid")
            print("5 - back")
            d = input("choose(1-5): ")

            if d == "1":
                physical.bmi_check(p)
                physical.symptom_check()

            elif d == "2":
                wellness.daily_wellness_score()

            elif d == "3":
                mental.mind_mood_check()

            elif d == "4":
                firstaid.firstaid()

            elif d == "5":
                pass
            else:
                print("that doesn't work")

        elif c == "3":
            print("bye, take care of yourself")
            break
        else:
            print("wrong")

if __name__ == "__main__":
    main()