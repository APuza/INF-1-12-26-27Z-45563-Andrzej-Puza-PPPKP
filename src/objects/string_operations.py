class TextAnalyzer:
    def reverse_string(self, text):
        # Return the text in reverse order.
        return (text[::-1])

    def is_palindrome(self, text):
        # Check if text reads the same backward, ignoring case and spaces.
        # Only letter case and the space character " " are ignored - punctuation still counts.
            result = text.lower().replace(" ", "")
            return (result[::-1] == text.lower().replace(" ", ""))

    def count_vowels(self, text):
        # Count the vowels in text.
        # Vowels are a, e, i, o, u in either case (not y, not letters with accents).
            count = 0
            for letter in text.lower():
                if letter in ("aeiou"):
                    count += 1
            return count

    def capitalize_words(self, text):
        # Make the first letter of each word uppercase.
        # Words are separated by spaces. Only the first letter changes - the other letters
        # and the spaces stay as they are ("hELLO  it's" -> "HELLO  It's").
            result = []
            words = text.split(" ")
            for word in words:
                if word:
                    new_word = word[0].upper() + word[1:]
                    result.append(new_word)
                else:
                    result.append("")
            return " ".join(result)

    def count_words(self, text):
        # Count the words in text.
        # Words are separated by any whitespace (spaces, tabs, new lines).
        return len(text.split())

    def count_character(self, text, character):
        # Count how many times character appears in text. character is a single character (case-sensitive).
            count = 0
            for letter in text:
                if letter == character:
                    count += 1
            return count

    def truncate(self, text, max_length, suffix="..."):
        # Shorten text to max_length characters, including suffix: "Hello world", 8 -> "Hello...".
        # Text that already fits is returned unchanged. The result is never longer than max_length:
        # if even the suffix does not fit, return text[:max_length] without a suffix.
            if len(text) <= max_length:
                return text
            elif len(suffix) > max_length:
                return text[:max_length]
            else:
                return text[:(max_length - len(suffix))]+suffix

    def case_variants(self, text):
        # Return (text.upper(), text.lower(), text.capitalize()).
        # capitalize() makes only the first character uppercase and the rest lowercase.
        return (text.upper(), text.lower(), text.capitalize())

    def normalize(self, text):
        # Return text without leading/trailing whitespace (strip()) and in lowercase.
        # Use lower() (casefold() would also change letters like "ß" into "ss").
        # Strings are immutable: methods return a new string and the original is not changed.
        return text.strip().lower()

    def replace_word(self, text, old, new):
        # Return text with every occurrence of old replaced by new (str.replace). old is not empty.
        return text.replace(old, new)

    def find_position(self, text, sub):
        # Return the index where sub first appears in text, or -1 if it is missing (str.find).
        return text.find(sub)

    def split_csv(self, line):
        # Split line on commas and strip spaces around each part: " a, b ,c" -> ["a", "b", "c"].
        # strip() removes any whitespace around a part, also tabs.
        # Empty fields are kept: "a,,b" -> ["a", "", "b"].
            result = []
            new_line = line.split(",")
            for text in new_line:
                result.append(text.strip())
            return result

    def join_words(self, words, separator):
        # Return the words joined with separator (separator.join(words)). Non-string elements raise TypeError.
        return separator.join(words)

    def starts_and_ends(self, text, prefix, suffix):
        # Return (text.startswith(prefix), text.endswith(suffix)).
        return (text.startswith(prefix), text.endswith(suffix))

    def char_at(self, text, index):
        # Return the character at index (negative indexes count from the end). Out of range raises IndexError.
        return text[index]

    def escape_lengths(self):
        # Return the tuple (len("a\tb"), len("a\nb"), len(r"a\nb"), len("\\")).
        # \t and \n are ONE character each; in a raw string r"..." the backslash is a normal character; "\\" is one backslash.
        return (len("a\tb"), len("a\nb"), len(r"a\nb"), len("\\"))

    def classify_char(self, char):
        # Return "digit", "letter", "space" or "other" using char.isdigit(), char.isalpha() and char.isspace().
            if char.isdigit():
                return "digit"
            elif char.isalpha():
                return "letter"
            elif char.isspace():
                return "space"
            else:
                return "other"
