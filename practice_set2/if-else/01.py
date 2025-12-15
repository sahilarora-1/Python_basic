#program to take input from user and print whether positive, negative or zero.
num=int(input("Enter a number (to check whether positive, negative or zero)"))
if(num>0):
    print(f"{num} is positive")

elif(num<0):
    print(f"{num} is negative")
else:
    print("It is Zero")
