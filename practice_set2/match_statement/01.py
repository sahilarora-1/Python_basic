day=int(input("Enter number between 1-7=="))
match day:
    case 1:
        print("Monday")
    case 2:
        print("Tudesday")
    case 3:
        print("Wednesday")
    case 4:
        print("Thursday")
    case 5:
        print("Friday")
    case 6:
        print("Saturday")
    case 7:
        print("Sunday")
    case _:
        print("Enter a valid day number")
