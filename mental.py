# mental.py
# mind & mood check

def mind_mood_check():
    print("Mind & Mood Check")
    s1 = input("Felt stressed today? (y/n): ").lower()
    s2 = input("Felt anxious? (y/n): ").lower()
    s3 = input("Low energy? (y/n): ").lower()
    s4 = input("Felt sad? (y/n): ").lower()
    rate = input("Rate mood 1(low) - 5(high): ")
    try:
        rate = int(rate)
    except:
        rate = 3
    score = 0
    for x in (s1, s2, s3, s4):
        if x == "y":
            score += 1
    if rate <= 2:
        score += 1
    print("Mind & Mood Score:", score)
    if score <= 2:
        print("Mood seems okay today.")
    elif score <= 4:
        print("Try relaxing or taking small breaks.")
    else:
        print("Consider talking to someone you trust.")