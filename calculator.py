#My First GitHub edit
def calculator(x, y, operator):
    """Simple Calculator"""
    if operator == "+":
        return x + y
    elif operator == "-":
        return x - y
    elif operator == "*":
        return x * y
    elif operator == "/":
        if y == 0:
            return "Error: Can't divide by zero" 
        else:
            return x / y
    elif operator == "**":
        return x ** y
    elif operator == "%":
        if y == 0:
            return "Error: Modulo by zero not possible"
        else:
            return x % y
    elif operator == "//":
        if y == 0:
            return "Error: Can't divide by zero"
        else:
            return x // y
    else:
        return None
    
#Welcome
print("=" * 40)
print("WELCOME TO THE CALCULATOR!".center(40))
print("=" * 40)

#User info
user_name = input("Enter Your Name: ")
print(f"Your Name: {user_name}")
user_age = input("Enter Your Age: ")
print(f"Age: {user_age} years old")

valid_operator = ["+", "-", "*", "/", "**", "%", "//"]

#Starting the operation
while True:
    try:
        x = float(input("Enter first number: "))
        y = float(input("Enter second number: "))  
    except ValueError:
        print("Please enter valid numbers")
        continue

    #Checking for valid operator
    while True:
        operator = input(f"Choose operator: {', '.join(valid_operator)}: ").strip()
        if operator in valid_operator:
            break
        else:
            print(f"Please choose a valid operator from {', '.join(valid_operator)}: ")

    result = calculator(x, y, operator)

    if result is None:
        print("Invalid operation")
    elif isinstance(result, str):
        print(f"Result: {x:.2f} {operator} {y:.2f} = {result}")
    else:
        print(f"Result: {x:.2f} {operator} {y:.2f} = {result:.2f}")

    #Asking if user wish to continue with calculator
    while True:
        continue_calc = input("Do you want to make another operation? (y/n): ").strip().lower()
        if continue_calc in ["y", "yes"]:
            print("Meaow")
            break
        elif continue_calc in ["n", "no"]:
            print("Meaow Meaow")
            break
        else:
            print("Enter y or n")
    
    if continue_calc in ["n", "no"]:
        break

print(f"Thanks for using the calculator, {user_name}!👋")
