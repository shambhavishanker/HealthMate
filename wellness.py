# wellness.py
# Daily Wellness 0-5 score

def daily_wellness_score():
    print("Daily Wellness: answer y or n")

    q1 = input("Drank enough water today?(y/n) ").lower()
    q2 = input("Any physical activity today?(y/n) ").lower()
    q3 = input("Slept 7+ hours?(y/n) ").lower()
    q4 = input("Ate balanced meals?(y/n) ").lower()
    q5 = input("Reduced screen time?(y/n) ").lower()

    score = 0
    for ans in (q1, q2, q3, q4, q5):
        if ans == "y":
            score += 1

    print("Wellness Score:", score, "/5")

    if score == 5:
        print("Excellent day!")
    elif score >= 3:
        print("Good day overall.")
    elif score >= 1:
        print("Needs improvement.")
    else:
        print("Very low selfcare today.")