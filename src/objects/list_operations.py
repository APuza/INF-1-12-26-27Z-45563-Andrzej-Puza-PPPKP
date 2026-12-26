class NumberList:
    def __init__(self, numbers=None):
        # Save numbers or an empty list in self.numbers.
        if numbers is None:
             emptylist = []
             self.numbers = emptylist
        else:
             self.numbers = numbers

    def find_max(self):
        # Raise ValueError if self.numbers is empty.

        # Return the largest number.
            if not self.numbers:
                raise ValueError
            else:
                return max(self.numbers)

    def find_min(self):
        # Raise ValueError if self.numbers is empty.

        # Return the smallest number.
            if not self.numbers:
                raise ValueError
            else:
                return min(self.numbers)

    def average(self):
        # Raise ValueError if self.numbers is empty.

        # Return the average of the numbers.
        if not self.numbers:
            raise ValueError
        else:
            return (sum(self.numbers)/len(self.numbers))

    def reverse(self):
        # Return the numbers in reverse order.
        return self.numbers[::-1]

    def remove_duplicates(self):
        # Return the numbers without duplicates and keep their order.
            result = []
            for number in self.numbers:
                if number not in result:
                    result.append(number)
            return result

    def filter_even(self):
        # Return only the even numbers.
            result = []
            for number in self.numbers:
                if number %2 == 0:
                    result.append(number)
            return result   

    def sort_descending(self):
        # Return the numbers from largest to smallest.
        return sorted(self.numbers, reverse=True)

    def index_of(self, value):
        # Return the first index of value or -1 if it is missing.
            try:
                return self.numbers.index(value)
            except ValueError:
                return -1
