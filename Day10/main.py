from art import logo

def add(n1, n2):
    return n1 + n2
def subtract(n1, n2):
    return n1 - n2

def multiply(n1, n2):
    return n1 * n2

def divide(n1, n2):
    return n1 / n2

operations = { "+": add,"-": subtract,"*": multiply,"/": divide }

def calculator() :
    print(logo)
    num1 = int(input("Enter first number: "))
    answer = True

    while answer != False:
        print(""" 
        Choose The Operation
        + For Addition 
        - For Subtraction
        * For Multiplication
        / For Division
        """)
        symbol = input("Enter your choice: ")
        To_perform = ""
        if symbol in operations:
            To_perform = operations[symbol]
        else:
            print("Invalid Operation")
        num2 = int(input("Enter second number: "))
        solution = To_perform(num1, num2)
        print(f"{num1} {symbol} {num2} = {solution}")

        ans = input(f"Do you want to continue? calculating with {solution} (y/n): ").lower()
        if ans == "y":
            num1 = solution
        else:
            answer = False
            print("\n" * 20)
            calculator()

calculator()
