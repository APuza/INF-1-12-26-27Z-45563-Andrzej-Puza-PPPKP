from collections import deque


class DataStructureTools:
    def slices(self, values):
        # Return the tuple (values[1:3], values[-2:], values[::2], values[::-1]).
        # A slice is [start:stop:step]; stop is excluded, negative indexes count from the end, and the original is not changed.
        return values[1:3] ,values[-2:], values[::2], values[::-1]

    def edit_list(self, values):
        # Change values in place: append 4, insert 0 at the front, remove the first 2, extend with [5, 6].
        # Then pop the last element and return it. remove() raises ValueError if 2 is missing.
        values.append(4)
        values.insert(0,0)
        values.remove(2)
        values.extend([5,6])
        return values.pop()

    def run_stack(self, operations):
        # A stack is last in, first out (LIFO). Use a list: append() to push, pop() to pop.
        # operations is a list of ("push", value) or ("pop",). Return the popped values in order.
        # Popping an empty stack raises IndexError.
        stack = []
        popped = []
        for operation in operations:
            if operation[0] == "push":
                stack.append(operation[1])
            elif operation[0] == "pop":
                popped.append(stack.pop())
        return popped

    def run_queue(self, operations):
        # A queue is first in, first out (FIFO). Use collections.deque: append() to enqueue, popleft() to dequeue.
        # operations is a list of ("push", value) or ("pop",). Return the dequeued values in order.
        # Popping an empty queue raises IndexError.
        queue = deque()
        popped = []
        for operation in operations:
                if operation[0] == "push":
                    queue.append(operation[1])
                elif operation[0] == "pop":
                    popped.append(queue.popleft())
        return popped

    def pop_key(self, mapping, key):
        # Remove key from mapping and return its value (mapping.pop(key)). A missing key raises KeyError.
        return mapping.pop(key)

    def dict_views(self, mapping):
        # Return the tuple (list of keys, list of values, list of (key, value) pairs), in insertion order.
        keys = list(mapping.keys())
        values = list(mapping.values())
        items = list(mapping.items())
        return keys, values, items

    def edit_set(self, items):
        # Change the set in place: add 4, discard 99 (no error if missing), then remove 1 (KeyError if missing).
        # Return nothing.
            items.add(4)
            items.discard(99)
            items.remove(1)

    def head_and_tail(self, values):
        # Return (first, rest) using star unpacking: first, *rest = values. rest is always a list.
        # An empty sequence raises ValueError (nothing to unpack into first).
        a, *b = values
        return a, b

    def frequencies(self, values):
        # Return a dict mapping each value to how many times it appears, in order of first appearance.
        counts = {}
        for value in values:
            if value in counts:
                counts[value] +=1
            else:
                counts[value] = 1
        return counts

    def group_by_length(self, words):
        # Return a dict of lists: word length -> words of that length, in their original order (a nested structure).
        groups = {}
        for word in words:
            length = len(word)
            if length in groups:
                groups[length].append(word)
            else:
                groups[length] = [word]
        return groups 

    def names_sorted_by_age(self, people):
        # people is a list of dicts like {"name": "Ada", "age": 36}. Return the names from youngest to oldest.
        # People of the same age keep their original order (sorted() is stable). Do not change people.
        sorted_people = sorted(people, key=lambda person: person["age"])
        names = [sorted_person["name"] for sorted_person in sorted_people]    
        return names

    def sort_and_reverse(self, values):
        # Call values.sort(), then values.reverse(), and return the tuple of what the two calls returned.
        # Both change the list in place and return None - so "values = values.sort()" would lose the list.
        result_sort = values.sort()
        result_revers = values.reverse()
        return (result_sort, result_revers)

    def edit_slices(self, values):
        # Change values in place: replace values[1:3] with ["a", "b", "c"] (a slice can get a different number
        # of elements), then del values[0], then del values[-2:]. Return nothing.
            values[1:3] = ["a", "b", "c"]
            del values[0]
            del values[-2:]

    def remove_negatives_in_place(self, values):
        # Remove the negative numbers from values in place - the caller's list must change. Return nothing.
        # Do not call remove() while looping over the same list: the next element gets skipped.
        # Build the result and assign it to the whole slice instead: values[:] = [...].
        values[:]= [value for value in values if value>=0]

    def pop_first_and_clear(self, values):
        # Remove and return the first element with values.pop(0), then empty the list with values.clear().
        # clear() empties the same object, so every other name for this list sees it empty (values = [] would not).
        # pop() on an empty list raises IndexError.
            first_element = values.pop(0)
            values.clear()
            return first_element

    def edit_dict(self, mapping):
        # Change mapping in place, in this order: mapping["a"] = 1 (adds or overwrites - an existing key keeps its place),
        # mapping.update({"b": 2, "c": 3}), mapping.setdefault("a", 100) (a exists, so nothing changes),
        # mapping.setdefault("d", 4) (d is missing, so it is added), del mapping["c"].
        # Then return mapping.popitem() - it removes and returns the last inserted (key, value) pair.
            mapping["a"] = 1
            mapping.update({"b": 2, "c": 3})
            mapping.setdefault("a", 100)
            mapping.setdefault("d", 4)
            del mapping["c"]
            return mapping.popitem()

    def empty_groups(self, keys):
        # Return a dict that maps every key to its own new empty list.
        # dict.fromkeys(keys, []) would give every key the SAME list object - appending to one would change all.
            slownik = {}
            for key in keys:
                slownik[key] =[]
            return slownik

    def remove_zero_values(self, mapping):
        # Delete every key whose value is 0 from mapping, in place. Return nothing.
        # Deleting keys while looping over the dict itself raises RuntimeError - loop over list(mapping) instead.
            for mapp in list(mapping):
                if mapping[mapp] == 0:
                    del mapping[mapp]

    def keys_by_value(self, mapping):
        # Return the keys sorted by their values, largest first. Keys with equal values keep their dict order.
        # Use sorted(mapping.items(), key=...) or sorted(mapping, key=mapping.get).
            sorted_keys = sorted(mapping, key=mapping.get, reverse=True )
            return sorted_keys

    def get_path(self, data, keys, default=None):
        # data is a nested dict, e.g. {"a": {"b": 1}}. Follow keys one level at a time: get_path(data, ["a", "b"]) -> 1.
        # Return default if a key is missing or a value on the way is not a dict.
            current = data
            for key in keys:
                if not isinstance(current, dict):
                    return default
                elif key not in current:
                    return default
                current = current[key]
            return current

    def copy_and_clear(self, mapping):
        # Make backup = mapping.copy(), then empty mapping with mapping.clear(). Return backup.
        # The copy is a separate dict, so it keeps its items - but it is shallow: nested lists/dicts are shared, not copied.
                backup = mapping.copy()
                mapping.clear()
                return backup

    def tuple_methods(self, values, item):
        # Return (values.count(item), values.index(item)) - a tuple has only these two methods.
        # index() raises ValueError if item is missing.
        return (values.count(item), values.index(item))

    def sort_pair(self, a, b):
        # Return (a, b) with the smaller value first. Swap with tuple unpacking: a, b = b, a.
            if a > b:
                a, b = b, a
            return (a, b)

    def describe_point(self, point):
        # point looks like ((x, y), label). Unpack it in one step: (x, y), label = point.
        # Return f"{label} at {x},{y}". A wrong number of values raises ValueError.
            (x, y), label = point
            return f"{label} at {x},{y}"

    def count_by_cell(self, points):
        # points is a list of (x, y) tuples. Return a dict counting each point - tuples can be dict keys
        # because they are immutable and hashable (lists cannot).
            counts = {}
            for point in points:
                if point in counts:
                    counts[point] += 1
                else:
                    counts[point] = 1
            return counts

    def summarize(self, collection):
        # Return (len, min, max, sorted list) of any collection - list, tuple, set, str or dict.
        # The same built-in functions work on every collection; for a dict they use its keys.
                lentgh = len(collection)
                minimum = min(collection)
                maximum = max(collection)
                sort = sorted(collection)
                return (lentgh, minimum, maximum, sort)

    def any_all_negative(self, values):
        # Return (any value is negative, all values are negative) using any() and all().
        # For an empty collection any() is False and all() is True (nothing breaks the rule).
            any_negative = any(value < 0 for value in values)
            all_negative = all(value < 0 for value in values)
            return (any_negative, all_negative)

    def longest_word(self, words):
        # Return the longest word with max(words, key=len). On a tie the first one wins.
        # An empty list raises ValueError (as max() does).
        return max(words, key=len)
