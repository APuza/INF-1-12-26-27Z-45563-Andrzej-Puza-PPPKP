def safe_divide(a, b, default=None):
    # Divide a by b.
    # Return the default if b is zero.
   
    if b == 0:
        return default
    else:
        return a / b




def parse_int(value, default=None):
    # Convert value to an integer.
    # Return the default if conversion fails.
    try:
        return int(value)
    except (ValueError, TypeError):
        return default


def get_element(values, index):
    # Return the value at index.
    return values[index]


def safe_get(mapping, key, default=None):
    # Return the default if key is not in mapping.
    return mapping.get(key, default)


def validate_age(age):
    # Raise ValueError if age is below 0 or above 120.
    # Return True for a valid age.
    if age < 0:
        raise ValueError
    elif age > 120:
        raise ValueError
    else:
        return True


def divide_report(a, b):
    # Return the list of blocks that ran, in order, for:
    # try: a / b  ->  except ZeroDivisionError  ->  else (only when no error)  ->  finally (always).
    # Append "try", "except", "else" and "finally" to the list inside those blocks.
    blocks = []
    try:
        blocks.append("try")
        a / b 
    except ZeroDivisionError:
        blocks.append("except")
    else:
        blocks.append("else")
    finally:
        blocks.append("finally")
    return blocks
assert divide_report(1, 2) == ["try", "else", "finally"]

assert divide_report(1, 0) == ["try", "except", "finally"]

print("Wszystkie testy zaliczone!")


def convert_with_log(value, log):
    # try: return int(value)  finally: log.append("closed")
    # No except: a ValueError leaves the function, but finally still runs first.
    try:
        return int(value)
    finally:
        log.append("closed")
log = []

assert convert_with_log(3.9, log) == 3

assert log == ["closed"]

print("Test 1 zaliczony!")

def describe_error(value):
    # Try int(value). On ValueError return "Error: " + the error message (except ValueError as error: str(error)).
    # Return "OK" when there is no error.
    try:
        int(value)
    except ValueError as error:
        return "Error: " + str(error)
    else:
        return "OK"


def load_setting(settings, key):
    # Return settings[key]. If the key is missing, raise ValueError(f"Missing setting: {key}")
    # from the original KeyError (except KeyError as error: raise ValueError(...) from error).
    try:
        return settings[key]
        
    except KeyError as error:
        raise ValueError(f"Missing setting: {key}") from error

    
settings = {"host": "localhost", "port": 8080}
assert load_setting(settings, "host") == "localhost"
assert load_setting(settings, "port") == 8080
print("Test 2 zaliczony!")

def parse_or_log(text, log):
    # Return int(text). If it fails, append text to log and re-raise the same error with a bare "raise".
    try:
        return int(text)
    except:
        log.append(text)
        raise 


log = []
try:
    parse_or_log("abc", log)
except ValueError:
    assert log == ["abc"]
else:
    raise AssertionError("Oczekiwano ValueError")

print("Wszystkie testy zaliczone!  3")


def check_positive(value):
    # assert value > 0, "value must be positive"  - then return value.
    # A failed assert raises AssertionError. Asserts are for programmer mistakes, not user input
    # (python -O turns them off).
    assert value > 0, "value must be positive"
    return value



def lookup(container, key, default=None):
    # Return container[key], or default if it fails with IndexError (list) or KeyError (dict).
    # Catch both at once with their common parent class: except LookupError.
    # Other errors (e.g. TypeError for a list with a str key) must not be caught.
    try:
        return container[key]
    except LookupError:
        return default
        


def convert_status(value):
    # Try int(value) and return "ok". Use two separate except blocks:
    # except ValueError -> return "bad value" (e.g. "abc"), except TypeError -> return "bad type" (e.g. None, [1]).
    try:
        int(value)
        return "ok"
    except ValueError:
        return "bad value"
    except TypeError:
        return "bad type"


def classify_lookup(container, key):
    # Return container[key] if it works. Otherwise use two except blocks:
    # except KeyError -> return "missing key", except LookupError -> return "lookup failed".
    # Order matters: Python uses the first matching block, so the more specific KeyError must come first
    # (with LookupError first, the KeyError block would never run).
    try:
        return container[key]
    except KeyError:
        return "missing key"
    except LookupError:
        return "lookup failed"
