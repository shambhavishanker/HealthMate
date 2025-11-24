def bmi_check(person_info):
    h = person_info["Height"] / 100
    b = person_info["Weight"] / (h * h)
    b = round(b, 1)
    
    if b < 18.5:
        ca = "Underweight"
    elif b < 25:
        ca = "Normal" 
    elif b < 30:
        ca = "Overweight"
    else:
        ca = "Obese"
        
    print("BMI:", b, "(", ca, ")")
    return b, ca

def symptom_check():
    f = input("fever?(y/n) ")[0].lower()
    c = input("cough?(y/n) ")[0].lower()
    s = input("short breath?(y/n) ")[0].lower()
    
    if f == 'y' and c == 'y' and s == 'y':
        print("Seek medical attention")
    elif f == 'y' and c == 'y':
        print("rest and watch")
    elif f == 'y':
        print("check temp rest")
    elif c == 'y':
        print("drink water rest")
    else:
        print("No urgent pattern detected")