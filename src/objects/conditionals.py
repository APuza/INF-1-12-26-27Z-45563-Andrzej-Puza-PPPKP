class Classifier:
    def sign(self, value):
        # Return -1, 0, or 1 based on value.
        if value > 0:
            return 1
        elif value < 0:
            return -1
        else:
            return 0

    def absolute_value(self, value):
        # Return value without its sign.
        return abs(value)

    def max_of_two(self, a, b):
        # Return the larger value.
        if a > b:
            return a
        else:
            return b

    def grade(self, score):
        # Return A for scores of 90 or more.
        # Return B for scores of 80 or more.
        # Return C for scores of 70 or more.
        # Return D for scores of 60 or more.
        # Return F for lower scores.
        if score >= 90:
            return "A"
        elif score >= 80:
            return "B"
        elif score >= 70:
            return "C"
        elif score >= 60:
            return "D"
        else:
            return "F"

    def fizz_buzz(self, value):
        # Return FizzBuzz for multiples of 3 and 5.
        # Return Fizz for multiples of 3.
        # Return Buzz for multiples of 5.
        # Return the value otherwise.
            if value % 3 == 0 and value % 5 == 0:
                return "FizzBuzz"
            elif value % 3 == 0:
                return "Fizz"
            elif value % 5 ==0:
                return "Buzz"
            else:
                return value

    def classify_temperature(self, temperature):
        # Return cold below 15, warm from 15 to below 25, hot from 25 up.
        
        if temperature < 15:
            return "cold"
        elif temperature > 24:
            return "hot"
        else:
            return "warm"
    
    def clamp_to_limit(self, value, limit):
        # If value is greater than limit, replace it with limit. Return value.
        # A single if without else - nothing happens when the condition is False.
        if value > limit:
            value = limit
        return value

    def is_leap_year(self, year):
        # Return True for years divisible by 4, except years divisible by 100 that are not divisible by 400.
        # Use one condition combining and/or/not.
        if year % 4 == 0 and  (year % 100 != 0 or year % 400 == 0):
            return True
        else:
            return False

    def ticket_price(self, age, is_student):
        # Return 5 for age below 18. Otherwise check is_student inside that branch (nested if):
        # return 10 for students and 20 for everyone else.
        if age < 18:
            return 5
        else:
            if is_student:
                return 10
            else:
                return 20

    def http_status(self, code):
        # Use match/case: 200 -> "OK", 404 -> "Not Found", 500 | 502 | 503 -> "Server Error",
        # any other code from 400 to 499 -> "Client Error" (a case with a guard: case c if ...),
        # anything else -> "Unknown" (the wildcard case _).
        match code:
            case 200:
                return "OK"
            case 404:
                return "Not Found"
            case 500 | 502 | 503:
                return "Server Error"
            case c if 400 <= c <= 499:
                return "Client Error"
            case _:
                return "Unknown"
