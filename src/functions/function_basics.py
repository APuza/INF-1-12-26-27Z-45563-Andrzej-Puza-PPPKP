def print_sum(a, b):
    # Print a + b and return nothing.
    # A function without return gives None - printing a value is not the same as returning it.
    print (a + b)


def min_max(values):
    # Return two values: the smallest and the largest (return low, high - this is one tuple).
    # An empty list raises ValueError (as min() does).
        minimalne = min(values)
        maksymalne = max(values)
        return (minimalne, maksymalne)



def make_tag(text, *, tag="p"):
    # Return text wrapped in an HTML tag, e.g. "<p>hi</p>".
    # tag is keyword-only (after *): make_tag("hi", "b") raises TypeError, make_tag("hi", tag="b") works.
    # return "<"+(tag)+">"+(text)+"</"+(tag)+">" - pierwsza wersja
    return f"<{tag}>{text}</{tag}>"


def distance(a, b, /):
    # Return the distance between two numbers (always non-negative).
    # a and b are positional-only (before /): distance(a=1, b=2) raises TypeError.
    wynik = abs(a - b)
    print(wynik)
    return (wynik)

assert distance(10, 5) == 5
assert distance(5, 10) == 5
assert distance(-3, 4) == 7
assert distance(8, 8) == 0
try:
    distance(a=1, b=2)
except TypeError:
    pass
else:
    raise AssertionError("Oczekiwano TypeError")
print("Wszystkie testy zaliczone!")


def add_item(item, items=None):
    # Append item to items and return items. Without items start a new list for every call.
    # Do not use items=[] as the default - that one list is created once and shared by all calls.
    if items is None:
        items = []
    items.append(item)
    return items

print(add_item(10))
print(add_item(20))
numbers = [1, 2]
print(add_item(3, numbers))

def modify_argument(items):
    # Append 99 to items, then assign a new empty list to items. Return nothing.
    # The caller sees the append (same object), but not the assignment (it only rebinds the local name).
    items.append(99)
    items = []

numbers = [10, 20, 30]
result = modify_argument(numbers)
print("Lista po wywołaniu:", numbers)
print("Wartość zwrócona:", result)
assert numbers == [10, 20, 30, 99]
assert result is None
print("Wszystkie testy zaliczone!")    


def apply_twice(function, value):
    # Return function(function(value)). Functions are values: they can be passed as arguments.
    return function(function(value))

def apply_twice(function, value):
    return function(function(value))
def add_one(x):
    return x + 1


print("Dodawanie 1 dwa razy:", apply_twice(add_one, 2))



def sort_by_length(words):
    # Return the words sorted from shortest to longest. Use sorted() with key=lambda word: len(word).
    # Words of equal length keep their original order.
    return sorted(words, key=lambda word: len(word))


def deep_sum(items):
    # Return the sum of all numbers in a list that can contain nested lists, e.g. [1, [2, [3]]] -> 6.
    # Use recursion: call deep_sum for every element that is a list. The base case is a plain number.
    total = 0
    for item in items:
        if isinstance(item, list):
            total += deep_sum(item)
        else:
            total += item         
    return total
print("Wiele poziomów:", deep_sum([1, [5, [3, 2]], 5]))

def call_with(function, args, kwargs):
    # Return function called with args unpacked as positional and kwargs as keyword arguments:
    # function(*args, **kwargs).
    return function(*args, **kwargs)


def describe_call(a, /, b, *args, c, d=0, **kwargs):
    # Return the tuple (a, b, args, c, d, kwargs) to show how arguments are matched to parameters:
    # a is positional-only, b is positional or keyword, args collects extra positional arguments (a tuple),
    # c is keyword-only and required, d is keyword-only with a default, kwargs collects other keyword arguments (a dict).
    return (a, b, args, c, d, kwargs)


def rectangle_area(width: float, height: float) -> float:
    # Return width * height.
    # Also write a docstring - a string literal as the first line of the body, e.g.
    # """Return the area of a rectangle.""" - it becomes rectangle_area.__doc__ and is shown by help().
    # The ": float" and "-> float" annotations are type hints: documentation only, Python does not enforce them.
    """Return the area of a rectangle."""
    return width * height

print("Pole 10 x 10:", rectangle_area(10, 10))
print("Docstring:", rectangle_area.__doc__)
print("Adnotacje:", rectangle_area.__annotations__)



def count_up_to(limit):
    # A generator function: use yield to produce 1, 2, ..., limit one at a time (no list).
    # Calling it does not run the body yet - it returns a generator; next() runs it until the next yield,
    # and when the body ends next() raises StopIteration.
    for number in range(1, limit+1):
        yield(number)

print("Liczby do 5:", list(count_up_to(5)))



def squares():
    # An infinite generator: yield 1, 4, 9, 16, ... forever (while True + yield).
    # It works because values are produced lazily, only when asked for.
    number = 1
    while True:
        yield(number**2)
        number += 1
generator = squares()

print("Pierwszy kwadrat:", next(generator))

print("Drugi kwadrat:", next(generator))

print("Trzeci kwadrat:", next(generator))

print("Czwarty kwadrat:", next(generator))

print("Piąty kwadrat:", next(generator))