class TypeConverter:
    def get_type_name(self, value):
        # Return the type name of value.
        return type(value).__name__

    def to_int(self, value):
        # Convert value to an integer.
        return int(value)

    def to_float(self, value):
        # Convert value to a float.
        return float(value)

    def to_str(self, value):
        # Convert value to a string.
        return str(value)

    def to_bool(self, value):
        # Convert value to a boolean.
        return bool(value)

    def is_integer(self, value):
        # Check if value is an integer. bool is not an integer here.
        return type(value) == int

    def is_float(self, value):
        # Check if value is a float.
        return type(value) == float

    def true_division_type(self, a, b):
        # Return the type name of a / b. True division always returns a float.
            result = a / b
            return type(result).__name__

    def floor_division_type(self, a, b):
        # Return the type name of a // b. The result type depends on the operands.
                result = a // b
                return type(result).__name__

    def truncate(self, value):
        # Return value as an integer truncated toward zero (not rounded).
        return int(value)

    def sum_of_tenths(self):
        # Return the sum of 0.1 and 0.2.
        return 0.1 + 0.2

    def repeat(self, text, times):
        # Return text repeated times times (text * times).
        return text * times

    def to_bytes(self, text):
        # Return text encoded to bytes (utf-8).
        return bytes(text, "utf-8")

    def is_none(self, value):
        # Check if value is None. Only None - not 0, "", [] or False.
        return (value is None)

    def add_one(self, value):
        # Return value + 1. Must stay exact even for very large integers.
            value += 1
            return value

    def append_item(self, items, item):
        # Append item to the list in place and return None.
        items.append(item)

    def try_assign_string_index(self, text):
        # Try to assign "J" to text[0]. Strings are immutable, so this raises TypeError.
        text[0] = "J"

    def try_assign_tuple_index(self, items):
        # Try to assign 0 to items[0]. Tuples are immutable, so this raises TypeError.
        items[0] = 0

    def to_char(self, code):
        # Return the one-character string for this Unicode code point.
        return chr(code)

    def to_code(self, char):
        # Return the Unicode code point of this one-character string.
        return ord(char)

    def to_list(self, text):
        # Return the string as a list of single characters.
        return list(text)

    def join_chars(self, chars):
        # Join the list of characters into one string (no separator).
        return "".join(chars)

    def round_value(self, value):
        # Return value rounded to the nearest integer using round().
        return round(value)

    def mixed_sum_type(self, a, b):
        # Return the type name of a + b.
        return type(a + b).__name__

    def is_nan(self, value):
        # Check if value is NaN. NaN is the only value not equal to itself.
        return value != value

    def concat_str_int(self, text, number):
        # Return text + number. Python does not convert implicitly, so this raises TypeError.
        return text + number

    def from_bytes(self, data):
        # Decode bytes to a string (utf-8).
        return str(data, "utf-8")

    def aliased_lists(self):
        # Start with [1], bind a second name to the same list, append 2 via the second name.
        # Return the list seen through the first name - both names refer to one object.
            a = [1]
            b = a 
            b.append(2)
            return a

    def to_int_with_base(self, text, base):
        # Convert text to an integer written in the given base (2, 8, 16...).
        # With base 0 the prefix decides: "0b" binary, "0o" octal, "0x" hexadecimal.
        return int(text, base)

    def int_representations(self, value):
        # Return the tuple (binary, octal, hexadecimal) strings of value, e.g. "0b1010", "0o12", "0xa".
            dwojkowy = bin(value)
            osemkowy = oct(value)
            szesnastkowy = hex(value)
            return dwojkowy, osemkowy, szesnastkowy

    def complex_parts(self, value):
        # Return the tuple (real part, imaginary part, conjugate, absolute value) of a complex number.
            rzeczywista = value.real
            urojona = value.imag
            sprzezona = value.conjugate()
            modul_l_z = abs(value)
            return rzeczywista, urojona, sprzezona,modul_l_z

    def make_range(self, start, stop, step):
        # Return range(start, stop, step). stop is excluded and the range is immutable.
        return range(start, stop, step)

    def make_single_tuple(self, value):
        # Return a one-element tuple. (value) is just value in parentheses - the comma makes a tuple.
        return (value,)

    def to_bytearray(self, text):
        # Return text encoded (utf-8) as a bytearray - the mutable version of bytes.
        return bytearray(text, "utf-8")

    def is_hashable(self, value):
        # Check if value can be hashed (used as a dict key or set element).
        # Mutable containers (list, dict, set) are not hashable - hash() raises TypeError.
            try:
                hash(value)
                return True
            except TypeError:
                return False

    def try_add_to_frozenset(self, items, item):
        # Try to add item to a frozenset. frozenset is immutable and has no add(), so this raises AttributeError.
        items.add(item)

    def is_close(self, a, b):
        # Check if two floats are equal within a small tolerance (math.isclose), instead of using ==.
            import math
            return math.isclose(a, b)

    def append_inside_tuple(self, items, value):
        # items is a tuple whose first element is a list. Append value to that list and return items.
        # A tuple is immutable, but the objects inside it can still be mutable.
            items[0].append(value)
            return items

    def copied_lists(self):
        # Start with [1], make a copy, append 2 to the copy.
        # Return the original list - a copy is a separate object, unlike an alias.
            a = [1]
            b = a.copy()
            b.append(2)
            return a

    def dynamic_types(self):
        # Assign 5 to a variable, then "five", then None.
        # Return the tuple of type names it had after each assignment - one name can hold different types.
            x = 5
            type1 = type(x).__name__
            x = "five"
            type2 = type(x).__name__
            x = None
            type3 = type(x).__name__
            return (type1, type2, type3)

    def to_set(self, values):
        # Return set(values). A set keeps only unique, hashable elements and has no order.
        return set(values)

    def to_dict(self, pairs):
        # Return dict(pairs) from (key, value) pairs. Keys are unique (the last value wins),
        # must be hashable, and the dict keeps insertion order.
        return dict(pairs)

    def to_tuple(self, values):
        # Return tuple(values) - the immutable counterpart of list(values).
        return tuple(values)

    def to_memoryview(self, data):
        # Return memoryview(data) - a view of the same bytes buffer, without copying.
        # Writing through a view of a bytearray changes the bytearray; a view of bytes is read-only.
        return memoryview(data)


    def rebound_int(self):
        # Assign 5 to a, bind b to a, then do b += 1. Return a.
        # int is immutable, so += makes b point to a new object and a stays 5 (compare aliased_lists).
            a = 5
            b = a
            b += 1
            return a 

    def shallow_copied_nested(self):
        # Start with [[1]], make a copy, append 2 to the inner list through the copy.
        # Return the original - copy() is shallow, so the inner list is shared (compare copied_lists).
            a = [[1]]
            b = a.copy()
            b[0].append(2)
            return a 
