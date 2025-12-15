password=123
pin=int(input("Enter  numeric password="))
while(pin!=password):
    
    print("Invalid password\nTry Again!")
    pin=int(input("Enter  numeric password="))
    if (pin==password):
        print("Password Matched!")
        break

