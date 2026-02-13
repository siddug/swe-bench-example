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
        
        # Validate and sanitize input
        if not choice.isdigit() or int(choice) not in range(1, 6):
            print("Invalid choice! Please enter a number between 1 and 5.")
            exit(1)
            
        num1_input = input("Enter first number: ")
        num2_input = input("Enter second number: ")
        
        # Validate numeric input
        try:
            num1 = float(num1_input)
            num2 = float(num2_input)
        except ValueError:
            print("Error: Please enter valid numbers only.")
            exit(1)
        
        choice_int = int(choice)
        if choice_int == 1:
            result = calc.add(num1, num2)
            print(f"Result: {result}")
        elif choice_int == 2:
            result = calc.subtract(num1, num2)
            print(f"Result: {result}")
        elif choice_int == 3:
            result = calc.multiply(num1, num2)
            print(f"Result: {result}")
        elif choice_int == 4:
            try:
                result = calc.divide(num1, num2)
                print(f"Result: {result}")
            except ValueError as ve:
                print(f"Error: {ve}")
        elif choice_int == 5:
            result = calc.power(num1, num2)
            print(f"Result: {result}")
        else:
            print("Invalid choice!")
    except KeyboardInterrupt:
        print("\nOperation cancelled by user.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")