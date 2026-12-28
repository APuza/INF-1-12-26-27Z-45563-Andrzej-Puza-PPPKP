def swap(a, b):
    # Return the values in reverse order.
    return (b, a)


def increment(value, amount=1):
    # Add amount to value.
    value += amount
    return value


def decrement(value, amount=1):
    # Subtract amount from value.
    value -= amount
    return value


def accumulate(values):
    # Add all values.
    total = 0
    for value in values:
        total += value
    return total


def get_default_values():
    # Return the default name, age, and active values.
    return {"name": "", "age": 0, "active": False}


def chained_assignment():
    # Do a = b = [], then a.append(1), then return b.
    # Chained assignment binds both names to ONE object, so b sees the change.
    a = b = []
    a.append(1)
    return b

def is_valid_name(name):
    # Return True if name can be used as a variable name: it must be an identifier
    # (letters, digits and _, not starting with a digit - name.isidentifier())
    # and must not be a Python keyword such as "class" or "for" (keyword.iskeyword(name)).
    import keyword
    return name.isidentifier() and not (keyword.iskeyword(name))
 

def delete_variable():
    # Do x = 1, then del x, then return x.
    # del removes the name, so reading it afterwards raises NameError (UnboundLocalError inside a function).
    x = 1
    del x
    return x