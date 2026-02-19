# calculator.py - A simple calculator with a deliberate bug

class Calculator:
    """A simple calculator class with basic arithmetic operations."""
    
    def add(self, a: float, b: float) -> float:
        """Add two numbers."""
        return a + b
    
    def subtract(self, a: float, b: float) -> float:
        """Subtract two numbers."""
        return a - b
    
    def multiply(self, a: float, b: float) -> float:
        """Multiply two numbers."""
        return a * b
    
    def divide(self, a: float, b: float) -> float:
        """Divide two numbers."""
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b
    
    def power(self, a: float, b: float) -> float:
        """Calculate power of a number."""
        return a ** b

if __name__ == "__main__":
    calc = Calculator()
    
    print("Simple Calculator")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Power")
    
    try:
        choice = input("Enter your choice (1-5): ")
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        
        if choice == "1":
            result = calc.add(num1, num2)
            print(f"Result: {result}")
        elif choice == "2":
            result = calc.subtract(num1, num2)
            print(f"Result: {result}")
        elif choice == "3":
            result = calc.multiply(num1, num2)
            print(f"Result: {result}")
        elif choice == "4":
            result = calc.divide(num1, num2)
            print(f"Result: {result}")
        elif choice == "5":
            result = calc.power(num1, num2)
            print(f"Result: {result}")
        else:
            print("Invalid choice!")
    except ValueError as e:
        print(f"Invalid input: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")