# main.py
from operations import add, subtract, multiply, divide, power, modulus
from utils import get_number

def calculator():
    print("=== Python Calculator Project ===")
    
    while True:
        num1 = get_number("\nEnter the first number: ")
        num2 = get_number("Enter the second number: ")

        print("\nOperations:")
        print(" +  -> Addition")
        print(" -  -> Subtraction")
        print(" *  -> Multiplication")
        print(" /  -> Division")
        print(" %  -> Modulus")
        print(" ** -> Power")
        print(" q  -> Quit")
        
        operation = input("Choose operation: ").strip()
        
        if operation == 'q':
            print("Exiting calculator. Goodbye!")
            break
        
        if operation == '+':
            result = add(num1, num2)
        elif operation == '-':
            result = subtract(num1, num2)
        elif operation == '*':
            result = multiply(num1, num2)
        elif operation == '/':
            result = divide(num1, num2)
        elif operation == '%':
            result = modulus(num1, num2)
        elif operation == '**':
            result = power(num1, num2)
        else:
            print("Invalid operation! Try again.")
            continue

        print(f"Result: {result}")

if __name__ == "__main__":
    calculator()