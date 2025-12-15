num1=int(input("Enter first number="))
num2=int(input("Enter Second number="))
operation=input("Enter Operation(+,-,*,/)==")

match operation:
    case "+":
        print("Sum of (num1+num2)=",(num1+num2))
    case "-":
        print("Difference of (num1-num2)=",(num1-num2))
    case "*":
        print("Product of (num1*num2)=",(num1*num2))
    case "/":
        print("Sum of (num1/num2)=",(num1/num2))
    case _:
        print("Enter a valid operator")
    
