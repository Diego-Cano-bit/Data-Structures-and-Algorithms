# Commented by Antigravity
#
# Luhn Algorithm (Credit Card Number Validator)
# ---------------------------------------------
# Validates identification numbers (such as credit card numbers) using the
# Luhn checksum formula:
#   1. Remove formatting characters (hyphens and spaces).
#   2. Reverse the digits so we can process them from right to left.
#   3. Sum the digits in odd positions (1st, 3rd, 5th, ... from the right).
#   4. For digits in even positions (2nd, 4th, 6th, ... from the right):
#      double each digit; if the result is >= 10, sum its two digits.
#   5. Add both sums together. The number is valid if the total is divisible by 10.
#
# Time Complexity:  O(n), where n is the number of digits
# Space Complexity: O(n), due to storing the cleaned and reversed strings

def is_valid_card_number(card_number):
    # Create a translation table to strip hyphens ('-') and spaces (' ').
    card_translation = str.maketrans({'-': '', ' ': ''})
    card_number = card_number.translate(card_translation)

    # Reverse the card number so indexing starts from the rightmost digit.
    sum_of_odd_digits = 0
    card_number_reversed = card_number[::-1]
    # Take every other digit starting at index 0 (1st, 3rd, 5th, ... from the right).
    odd_digits = card_number_reversed[::2]

    # Sum all digits in odd positions directly.
    for digit in odd_digits:
        sum_of_odd_digits += int(digit)

    # Take every other digit starting at index 1 (2nd, 4th, 6th, ... from the right).
    sum_of_even_digits = 0
    even_digits = card_number_reversed[1::2]
    for digit in even_digits:
        # Double the digit.
        number = int(digit) * 2
        # If doubling produces a two-digit number (10..18), add its two digits together
        # (e.g., 14 -> 1 + 4 = 5).
        if number >= 10:
            number = (number // 10) + (number % 10)
        sum_of_even_digits += number

    # Combine both sums and check whether the total is a multiple of 10.
    total = sum_of_odd_digits + sum_of_even_digits
    return total % 10 == 0

# Example tests (expected: True, False)
print(is_valid_card_number('4111-1111-4555-1142'))
print(is_valid_card_number('4111-1111-4555-1141'))