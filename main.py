class Calculator:
    def __init__(self, result: float=0.0):
        self.result = result
    def __init__(self) -> None:
        self.result = 0.0
        print("Calculator initialized. Current result: 0.0")
    def add(self, a: float, b: float) -> float:
        self.result = a + b
        print(f"Operation: {a} + {b} = {self.result}")
        return self.result
    def subtract(self, a: float, b: float) -> float:
        self.result = a - b
        print(f"Operation: {a} - {b} = {self.result}")
        return self.result
    def multiply(self, a: float, b: float) -> float:
        self.result = a * b
        print(f"Operation: {a} * {b} = {self.result}")
        return self.result
    def divide(self, a: float, b: float) -> float:
        if b == 0:
            raise ValueError("Error: Division by zero is not allowed.")
        self.result = a / b
        print(f"Operation: {a} / {b} = {self.result}")
        return self.result
    def getResult(self) -> float:
        return self.result
    def clear(self) -> None:
        self.result = 0.0
        print("Calculator cleared. Result reset to 0.0")

class CalculatorUI:
    def __init__(self, calculator: Calculator=None, uses=None):
        self.calculator = calculator
        self.uses = uses
    def __init__(self) -> None:
        self.calculator = Calculator()
        print("CalculatorUI initialized.")
    def start(self) -> None:
        print("Welcome to the Python Calculator Application!")
        while True:
            self.showMenu()
            choice = input("Enter your choice (1-6): ").strip() # FR-008
            if choice == '6':
                print("Exiting application. Goodbye!") # FR-010
                break
            elif choice in ['1', '2', '3', '4']:
                self.performCalculation(choice) # FR-009
            elif choice == '5':
                self.performCalculation(choice) # FR-006, FR-009
            else:
                print("Invalid choice. Please enter a number between 1 and 6.") # FR-008
            print("-" * 30) # Separator for clarity
    def showMenu(self) -> None:
        print("\n--- Calculator Menu ---")
        print(f"Current Result: {self.calculator.getResult():.2f}") # FR-007, floating-point precision NFR
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Clear")
        print("6. Exit")
        print("-----------------------")
    def getNumberInput(self, prompt: str) -> float:
        while True:
            try:
                value = float(input(prompt))
                return value
            except ValueError:
                print("Invalid input. Please enter a valid floating-point number.") # FR-008, NFR for clear error messages
    def performCalculation(self, choice: str) -> None:
        if choice == '5':
            self.calculator.clear() # FR-006
            return
        num1 = self.getNumberInput("Enter the first number: ")
        num2 = self.getNumberInput("Enter the second number: ")
        try:
            operator = ""
            result = 0.0
            if choice == '1':
                operator = '+'
                result = self.calculator.add(num1, num2) # FR-001
            elif choice == '2':
                operator = '-'
                result = self.calculator.subtract(num1, num2) # FR-002
            elif choice == '3':
                operator = '*'
                result = self.calculator.multiply(num1, num2) # FR-003
            elif choice == '4':
                operator = '/'
                result = self.calculator.divide(num1, num2) # FR-004
            print(f"\nResult: {num1} {operator} {num2} = {result:.2f}") # NFR for floating-point precision
        except ValueError as e:
            print(f"Calculation Error: {e}") # FR-004, NFR for clear error messages
        except Exception as e:
            print(f"An unexpected error occurred: {e}") # Generic error handling

if __name__ == "__main__":
    calculator = Calculator()
    try:
        calculator_ui = CalculatorUI(calculator)
    except TypeError:
        calculator_ui = CalculatorUI()
    if hasattr(calculator_ui, 'calculator') and getattr(calculator_ui, 'calculator', None) is None:
        setattr(calculator_ui, 'calculator', calculator)
    if hasattr(calculator_ui, 'start') and callable(getattr(calculator_ui, 'start')):
        calculator_ui.start()

