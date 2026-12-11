print("Welcome to calculator")
a= float(input("Enter a number: "))
b = float(input("Enter b number: "))
choice = int(input("""Enter your choice: 
                        1.Addition
                        2.Subtraction
                        3.Multiplication
                        4.Division
                        5.Modulus
                        6.Exponent
                        7.Floor Division
                        8.Exit
                        Enter your choice: """))  
match choice:   
    case 1:
        print("Addition is: ",a+b)
    case 2:
        print("Subtraction is: ",a-b)
    case 3:
        print("Multiplication is: ",a*b)
    case 4:
        print("Division is: ",a/b)
    case 5:
        print("Modulus is: ",a%b)
    case 6:
        print("Exponent is: ",a**b)
    case 7:
        print("Floor Division is: ",a//b)
    case 8:
        print("Thank you for using calculator!")
    case _:
        print("Invalid choice")