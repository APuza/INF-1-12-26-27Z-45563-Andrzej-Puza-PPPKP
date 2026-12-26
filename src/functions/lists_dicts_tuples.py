def create_dict(keys, values):
    # Make a dictionary from matching keys and values.
    return dict(list(zip(keys, values)))

print(create_dict(["a", "b", "c"], [10, 20, 30]))


def get_first_and_last(values):
    # Raise ValueError if values is empty.

    # Return the first and last values.
    if not values:
        raise ValueError
    return (values[0], values[-1])


def list_to_tuple(values):
    # Convert the list to a tuple.
    return tuple(values)


def tuple_to_list(values):
    # Convert the tuple to a list.
    return list(values)


def count_occurrences(values, target):
    # Count how many times target appears in values.
    return values.count(target)


def get_value_or_default(mapping, key, default=None):
    # Return the default if key is not in mapping.
    return mapping.get(key, default)


def merge_dicts(first, second):
    # Combine both dictionaries and use values from second for repeated keys.
    result = {}
    for key in first:
        result[key] = first[key]  
    for key2 in second:
        result[key2] = second[key2]
    return result


def sorted_keys(mapping):
    # Return the keys in sorted order.
    return sorted(mapping.keys())
