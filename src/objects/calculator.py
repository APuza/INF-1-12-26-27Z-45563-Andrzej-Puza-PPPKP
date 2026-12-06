class Calculator:
    def add(self, a: float, b: float) -> float:
        # Use `+` operator.
        return a + b
        

    def subtract(self, a: float, b: float) -> float:
        # Use `-` operator.
        return a - b

    def multiply(self, a: float, b: float) -> float:
        # Use `*` operator.
        return a * b

    def divide(self, a: float, b: float) -> float:
        # Raise ValueError exception if b is 0.

        if b == 0:
            raise ValueError("Cannot divide by zero")

    # Use `/` operator.
        return a / b
