def read_text(prompt):
    # Read text from input.
    # Return it exactly as typed - spaces at the start and end are kept.
    return input(prompt)

#tekst = read_text("Wpisz tekst: ")

#print("Wpisano:", tekst)


def read_integer(prompt):
    # Read an integer from input.
    return int(input(prompt))


def read_float(prompt):
    # Read a float from input.
    return float(input(prompt))


def print_greeting(name):
    # Print a greeting for name.
    print(f"Hello, {name}!")
#print_greeting("Andrzej")

def print_lines(lines):
    # Print each line on a new line.
    # An empty list prints nothing (not even an empty line).
    for line in lines:
        print(line)




def format_output(label, value):
    # Return label and value separated by a colon.
    return (f"{label}: {value}")


def read_numbers(prompt):
    # Read one line with integers separated by whitespace and return them as a list of ints.
    # A part that is not an integer raises ValueError (do not skip it).
    text = input(prompt)
    parts = text.split()
    numbers = []
    for number in parts:
        numbers.append(int(number))
    return numbers

    #return [int(number) for number in input(prompt).split()]

def read_until_eof(prompt):
    # Keep reading lines until input() raises EOFError (end of input, Ctrl+D) and return them as a list.
    lines = []
    while True:
        try:
            lines.append(input(prompt))
        except EOFError:
            break
    return lines


def print_values(values, sep=" ", end="\n"):
    # Print all values in one call, separated by sep and finished with end (print's sep and end).
    print(*values, sep=sep, end=end)


def print_error(message):
    # Print message to standard error (sys.stderr), not to standard output.
    import sys
    print(message, file=sys.stderr)


def format_row(name, price):
    # Return name left-aligned in 10 characters, "|", then price right-aligned in 10 characters
    # with a thousands separator and 2 decimal places, e.g. "Tea       |  1,234.50".
    # A width is a minimum: longer names and prices are not cut.
    return(f"{name:<10}|{price:>10,.2f}")
#print(format_row("Chocolate", 1234567.89))

def write_file(path, text):
    # Write text to the file (utf-8). Mode "w" creates the file or overwrites its content.
    with open(path, "w", encoding="utf-8", newline="") as file:
        file.write(text)


write_file("test.txt", "teste4.")
with open("test.txt", "r", encoding="utf-8") as file:
    content = file.read()
print("Zawartość pliku:", content)

def append_file(path, text):
    # Append text to the end of the file (utf-8). Mode "a" creates the file if it is missing.
    with open(path, "a", encoding="utf-8", newline="") as file:
        file.write(text)


def read_file(path):
    # Return the whole content of the file (utf-8). A missing file raises FileNotFoundError.
    with open(path, "r", encoding="utf-8") as file:
        content = file.read()
    return (content)


def read_lines(path):
    # Return the lines of the file (utf-8) as a list, without the trailing newline characters.
    with open(path, "r", encoding="utf-8") as file:
        lines = []
        for line in file:
            lines.append(line.rstrip("\n"))
    return lines

with open("test_lines.txt", "w", encoding="utf-8") as file:
    file.write("Ala ma kota.\n")
    file.write("Kot ma Alę.\n")
    file.write("123.\n")
wynik = read_lines("test_lines.txt")
print("Odczytane linie:", wynik)

def copy_binary(source, target):
    # Copy the file source to target byte by byte and return the number of bytes copied.
    # Open both files in binary mode ("rb" / "wb"): data is bytes, nothing is decoded,
    # so it works for images and other non-text files. A missing source raises FileNotFoundError.
    count = 0
    with open(source, "rb") as filesource:
        with open(target, "wb") as filewrite:
            while True:
                data = filesource.read(1)
                if data == b"":
                    break
                filewrite.write(data)
                count += 1
    return count






def save_lines(path, lines):
    # Write each line to the file (utf-8) with print(line, file=file) - print adds the newline.
    # Values that are not strings are converted like print() does on screen.
    with open(path, "w", encoding="utf-8") as file:
        for line in lines:
           print(line, file=file)


save_lines("test_save.txt", ["Andrzej", 100, 3.14, "Zażółć gęślą jaźń"])

with open("test_save.txt", "r", encoding="utf-8") as file:
    content = file.read()

print("Zawartość pliku:")
print(content)