class Variable:
    def __init__(self, value=0):
        # Save value in the object.
        self.value = value

    def get(self):
        # Return the saved value.
        return self.value
    
    def set(self, value):
        # Save value in the object.
        self.value = value

    def increment(self, amount=1):
        # Add amount to the saved value.
        self.value += amount

    def decrement(self, amount=1):
        # Subtract amount from the saved value.
        self.value -= amount

    def reset(self, value=0):
        # Set the saved value to value.
        self.value = value

    def swap_with(self, other):
        # Swap the saved values of both objects.
        self.value, other.value = other.value, self.value
