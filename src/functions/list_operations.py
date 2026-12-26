def find_max(numbers):
    # Raise ValueError if numbers is empty.

    # Return the largest number.
    if not numbers:
        raise ValueError
    else:
        return max(numbers)


def find_min(numbers):
    # Raise ValueError if numbers is empty.

    # Return the smallest number.
    if not numbers:
        raise ValueError
    else:
        return min(numbers)


def average(numbers):
    # Raise ValueError if numbers is empty.

    # Return the average of the numbers.
    if not numbers:
        raise ValueError
    else:
        return (sum(numbers)/len(numbers))


def reverse_list(numbers):
    # Return the numbers in reverse order.
    return numbers[::-1]


def remove_duplicates(numbers):
    # Return the numbers without duplicates and keep their order.
    result = []
    for number in numbers:
        if number not in result:
            result.append(number)
    return result        


            


def filter_even(numbers):
    # Return only the even numbers.
    result = []
    for number in numbers:
        if number %2 == 0:
            result.append(number)
    return result      


def sort_descending(numbers):
    # Return the numbers from largest to smallest.
    return sorted(numbers, reverse=True)


def index_of(numbers, value):
    # Return the first index of value or -1 if it is missing.
    try:
        return numbers.index(value)
    except ValueError:
        return -1