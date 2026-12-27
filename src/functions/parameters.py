def greet(name, greeting="Hello"):
    # Return the greeting and name with an exclamation mark.
    return (f"{greeting}, {name}!")


def power(base, exponent=2):
    # Raise base to exponent.
    return base**exponent


def sum_all(*args):
    # Add all arguments.
    return sum(args)


def build_profile(name, **kwargs):
    # Make a dictionary with name and all keyword values.
    # Keys keep this order: "name" first, then the keyword arguments in the order they were given.
    result = {}
    result["name"] = name
    result.update(kwargs)

    return result



def repeat(text, times=2, separator=""):
    # Repeat text times and put separator between copies.
    return separator.join([text] * times)
