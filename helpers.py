
def get_text(question):
    answer = input(question)
    return answer

def get_int(question):
    while True:
        answer = input(question)
        if answer.isdigit():
            return int(answer)
        print("Numbers only please")

def get_float(question):
    while True:
        answer = input(question)
        try:
            return float(answer)
        except:
            print("Need a number like 5 or 5.5")