def firstaid():
    print("first aid")
    print("First Aid Help")
    print("What's wrong?")
    print("1. Cut or scrape")
    print("2. Burn")
    print("3. Nosebleed")
    print("4. Dehydrated")
    print("5. Fever")
    print("6. Cold or cough")
    n = input("pick 1-6: ")
    
    if n == "1":
        print("Cut: Rinse wound with clean water, apply antiseptic, cover with dressing")
    elif n == "2":
        print("Burn:wash under cool water for 10 mins, no ice")
    elif n == "3":
        print("Nosebleed: lean forward pinch nose") 
    elif n == "4":
        print("Dehydration: have water,electrolytes and rest")
    elif n == "5":
        print("Fever: rest,have fluids, cool cloth on forehead")
    elif n == "6":
        print("Cold: have warm drinks, rest see doc if bad")
    else:
        print("not valid, try again")