class Greeter:
    def __init__(self, greeting="Hello", punctuation="!"):
        # Save greeting and punctuation in the object.
        self.greeting = greeting
        self.punctuation = punctuation

    def greet(self, name):
        # Return the greeting, name, and punctuation.
        return (f"{self.greeting}, {name}{self.punctuation}")
