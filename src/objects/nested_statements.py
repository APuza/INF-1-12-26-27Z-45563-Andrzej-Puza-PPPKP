class Matrix:
    def count_even_in_matrix(self, matrix):
        # Count the even numbers in the matrix.
            count = 0
            for row in matrix:
                for number in row:
                    if number % 2 == 0:
                        count += 1
            return count    

    def flatten(self, matrix):
        # Put all values in one list. The matrix is a list of rows (only one level of nesting).
            result = []
            for row in matrix:
                for number in row:
                    result.append(number)
            return result

    def transpose(self, matrix):
        # Swap the rows and columns. All rows have the same length.
            result = []
            if not matrix:
                return []
            for col in range(len(matrix[0])):
                new_row = []
                for row in matrix:
                    new_row.append(row[col])
                result.append(new_row)
            return result

    def find_pairs_with_sum(self, numbers, target):
        # Return pairs of numbers that add up to target.
        # Each pair keeps the order of the list: (earlier number, later number).
            result = []
            for number1 in range(len(numbers)):
                for number2 in range(number1+1,len(numbers)):
                    if numbers[number1] + numbers[number2] == target:
                        result.append((numbers[number1], numbers[number2]))
            return result

    def classify_numbers(self, numbers):
        # Group the numbers as negative, zero, or positive.
        # Return a dict with all three keys, even when a group is empty.
            result = {"negative": [], "zero": [], "positive": []}
            for number in numbers:
                if number < 0:
                    result["negative"].append(number)
                elif number == 0:
                    result["zero"].append(number)
                else:
                    result["positive"].append(number)
            return result

    def first_negative_per_row(self, matrix):
        # For each row return its first negative number, or None if the row has none.
        # break inside the inner loop leaves only the inner loop - the outer loop goes on to the next row.
            result = []
            for row in matrix:
                    first_negative = None
                    for number in row:
                        if number < 0:
                            first_negative = number
                            break
                    result.append(first_negative)
            return result

    def find_in_matrix(self, matrix, target):
        # Return (row, column) of the first occurrence of target, searching row by row, or None if missing.
        # break would leave only the inner loop - use return (or a flag) to stop both loops.
            for row_index, row in enumerate(matrix):
                for col_index, value in enumerate(row):
                    if value == target:
                        return (row_index,col_index)
            return None

    def sum_valid_numbers(self, texts):
        # Add the texts that are valid integers (int(text)) and skip the others.
        # Put try/except ValueError inside the loop, so one bad value does not stop the whole loop.
            result = 0
            for text in texts:
                try:
                    result += int(text)
                except ValueError:
                    continue
            return result
