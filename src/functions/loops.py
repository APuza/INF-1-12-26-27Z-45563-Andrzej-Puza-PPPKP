def sum_to(number):
    # Add the numbers from 1 to number.
    # For number below 1 there is nothing to add, so return 0.
    total = 0
    if number < 1:
        return 0
    for value in range(1, number+1):
        total += value
    return total


print("Suma do 5:", sum_to(5))

print("Suma do 10:", sum_to(10))

print("Suma do 1:", sum_to(1))


def factorial(number):
    # Raise ValueError if number is negative.

    # Multiply the numbers from 1 to number.
    total = 1
    if number < 0:
        raise ValueError
    for value in range(1, number+1):
        total *= value
    return total


def count_down(number):
    # Return the numbers from number down to 1.
    # For number below 1 return an empty list.
    if number < 1:
        return []
    return list(range(number,0,-1))


print("Odliczanie od 5:", count_down(5))
print("Odliczanie od 3:", count_down(3))
print("Odliczanie od -1:", count_down(-1))


def count_digits(number):
    # Count the digits without the sign.
    return len(str(abs(number)))


def multiplication_table(number, limit=10):
    # Return the first limit multiples of number.
    # For limit below 1 return an empty list.
    result = []
    if limit < 1:
        return result
    for values in range(1, limit+1):
        result.append(number * values)
    return result

print("Tabliczka 3:", multiplication_table(3, 5))


def sum_even(number):
    # Add the even numbers from 1 to number.
    # For number below 2 there is nothing to add, so return 0.
    result = 0
    if number < 2:
        return 0
    for values in range(1, number+1):
        if values % 2 == 0:
            result += values
    return result


def fibonacci(count):
    # Return the first count numbers in the Fibonacci sequence.
    # For count below 1 return an empty list.
    result = []
    a = 0
    b = 1
    if count < 1:
        return []
    for value in range(count):
        result.append(a)
        a, b = b, a + b
    return result

print("Fibonacci 10:", fibonacci(10))


def sum_until_zero(numbers):
    # Add the numbers in order and stop at the first 0 (use break). Numbers after the 0 are ignored.
    total = 0
    for number in numbers:
        if number == 0:
            break
        total += number
    return total


def sum_skipping_negatives(numbers):
    # Add the numbers, skipping every negative one (use continue).
    total = 0
    for number in numbers:
        if number < 0:
            continue
        total += number
    return total


def is_prime(number):
    # Return True if number is prime. Numbers below 2 are not prime.
    # Use for/else: break when you find a divisor; the else block runs only if the loop did not break.
    if number < 2:
        return False
    for value in range(2, number):
        if number % value == 0:
            break
    else:
        return True
    return False



def positions_of(values, target):
    # Return the indexes where target appears in values (use enumerate to get index and value together).
    result = []
    for index, value in enumerate(values):
        if target == value:
            result.append(index)
    return result



def add_pairwise(first, second):
    # Return the sums of elements at the same position (use zip). zip stops at the shorter sequence.
    result = []
    for a,b in zip(first, second):
        result.append(a+b)
    return result


def keys_above(scores, threshold):
    # Return the keys whose value is greater than threshold, in dict order (loop over scores.items()).
    result = []
    for key, value in scores.items():
        if value > threshold:
            result.append(key)
    return result
