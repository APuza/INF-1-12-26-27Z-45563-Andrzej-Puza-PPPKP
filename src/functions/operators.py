def modulo(a, b):
    # Return the remainder after dividing a by b.
    return a % b


def floor_divide(a, b):
    # Divide a by b and round down to a whole number.
    return a // b

def power(base, exponent):
    # Raise base to exponent.
    return base ** exponent

def divide_with_remainder(a, b):
    # Return the whole-number result and remainder.
    return (a // b, a % b)


def is_even(value):
    # Check if value is even.
    return value % 2 == 0


def is_odd(value):
    # Check if value is odd.
    return value % 2 != 0


def logical_and(a, b):
    # Return the result of a and b.
    return a and b


def logical_or(a, b):
    # Return the result of a or b.
    return a or b


def logical_not(value):
    # Return the opposite of value.
    return not value


def divide(a, b):
    # Return a / b. True division always returns a float.
    return a / b


def precedence():
    # Return the tuple (2 + 3 * 4, (2 + 3) * 4, -2 ** 2, 2 * 3 ** 2).
    # * binds tighter than +, and ** binds tighter than unary minus.
    return (2 + 3 * 4, (2 + 3) * 4, -2 ** 2, 2 * 3 ** 2)


def guarded_divide(a, b):
    # Return "a != 0 and b / a" - short-circuit must prevent the division when a is 0.
    return a != 0 and b / a


def is_same_object(a, b):
    # Return whether a and b are the same object ("a is b"). Negation "is not" is not(a is b).
    return a is b


def is_member(container, item):
    # Return whether item is a member of container ("item in container"). Negation is "not in".
    return item in container


def is_not_same_object(a, b):
    # Return whether a and b are different objects ("a is not b").
    return a is not b


def is_not_member(container, item):
    # Return whether item is not a member of container ("item not in container").
    return item not in container


def bitwise_and(a, b):
    # Return a & b. Works bit by bit and does not short-circuit like "and".
    return a & b


def bitwise_or(a, b):
    # Return a | b.
    return a | b


def bitwise_xor(a, b):
    # Return a ^ b - bits that are set in exactly one of the operands.
    return a ^ b


def bitwise_not(value):
    # Return ~value. For integers ~x equals -x - 1.
    return ~value


def shift_left(value, bits):
    # Return value << bits (multiply by 2 ** bits).
    return value << bits


def shift_right(value, bits):
    # Return value >> bits (floor-divide by 2 ** bits). A negative bits count raises ValueError.
    return value >> bits


def compare_all(a, b):
    # Return the tuple (a == b, a != b, a < b, a <= b, a > b, a >= b).
    return (a == b, a != b, a < b, a <= b, a > b, a >= b)


def is_strictly_ascending(a, b, c):
    # Return the chained comparison "a < b < c" (means a < b and b < c, not (a < b) < c).
    return a < b < c


def logical_precedence():
    # Return the tuple (True or False and False, not True and False, not 1 == 2).
    # "not" binds weaker than ==, "and" binds tighter than "or".
    return (True or False and False, not True and False, not 1 == 2)


def associativity():
    # Return the tuple (2 ** 3 ** 2, 100 / 10 / 5, 10 - 4 - 3).
    # ** is right-associative, the other arithmetic operators are left-associative.
    return (2 ** 3 ** 2, 100 / 10 / 5, 10 - 4 - 3)


def value_or_default(value, default):
    # Return "value or default" - default replaces every falsy value (0, "", None, []).
    return value or default


def parity_label(value):
    # Return "even" or "odd" using a conditional expression ("x if condition else y").
    return "even" if value % 2 == 0 else "odd"


def augmented_assign(value, operator, amount):
    # Apply an augmented assignment: operator is one of
    # "+=", "-=", "*=", "/=", "//=", "%=", "**=", "&=", "|=", "^=", "<<=", ">>=".
    # Raise ValueError for any other operator.
    if operator == "+=":
        value += amount
    elif operator == "-=":
        value -= amount
    elif operator == "*=":
        value *= amount
    elif operator == "/=":
        value /= amount
    elif operator == "//=":
        value //= amount
    elif operator == "%=":
        value %= amount
    elif operator == "**=":
        value **= amount
    elif operator == "&=":
        value &= amount
    elif operator == "|=":
        value |= amount
    elif operator == "^=":
        value ^= amount
    elif operator == "<<=":
        value <<= amount
    elif operator == ">>=":
        value >>= amount
    else:
        raise ValueError
    return value
        


def extend_in_place(container, extra):
    # Do "container += extra" and return container.
    # For a list += changes the same object; for a tuple it creates a new one.
    container += extra
    return container


def concatenate(a, b):
    # Return a + b for sequences (lists, tuples, strings).
    return  a + b 


def repeat_sequence(sequence, times):
    # Return sequence * times. Note: [[0]] * 3 repeats references to the same inner list.
    return sequence * times


def squares_above(values, threshold):
    # Return the squares greater than threshold. Use the walrus operator:
    # [square for v in values if (square := v * v) > threshold]
    return [square for v in values if (square := v * v) > threshold]


def bitwise_precedence():
    # Return the tuple (1 | 2 == 3, 1 << 2 + 1, 1 | 2 & 0).
    # Arithmetic binds tighter than shifts, & tighter than |, and | tighter than ==.
    return (1 | 2 == 3, 1 << 2 + 1, 1 | 2 & 0)


def is_zero_or_divides(divisor, value):
    # Return "divisor == 0 or value % divisor == 0".
    # Short-circuit of "or" must skip the modulo when divisor is 0.
    return divisor == 0 or value % divisor == 0


def set_operations(a, b):
    # Return the tuple (a | b, a & b, a - b, a ^ b): union, intersection, difference, symmetric difference.
    return (a | b, a & b, a - b, a ^ b)


def merge_dicts(a, b):
    # Return a | b - a new dict; on duplicate keys the value from b wins.
    return a | b 


def unary_operators(value):
    # Return the tuple (-value, +value, -(-value)) using the unary minus and plus operators.
    return (-value, +value, -(-value))


def matmul(a, b):
    # Return a @ b - the matrix multiplication operator. No built-in type supports it;
    # it works only for objects whose class defines __matmul__ (operator overloading).
    return a @ b


def percent_format(template, values):
    # Return template % values - for strings % is the printf-style formatting operator, not modulo.
    return template % values
