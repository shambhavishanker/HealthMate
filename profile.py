
from helpers import get_text, get_int, get_float

def create_profile():
    n = input("Name: ")
    a = int(input("Age: "))
    h = float(input("Height(in cm): "))
    w = float(input("Weight(in kg): "))
    
    return {"Name": n, "Age": a, "Height": h, "Weight": w}