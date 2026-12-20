# Exercise 6 — Remove Duplicate Values
# Given:

# numbers = [10, 20, 10, 30, 20, 40, 50, 30]
# Write a function:
# def remove_duplicates(numbers):   

# Requirements:
# 1. Remove duplicate values.
# 2. Preserve the original order.
# 3. Return a new list.
# 4. Don't modify the original list.
# 5. Don't use set() for this exercise.

# Expected output:
# [10, 20, 30, 40, 50]

def remove_duplicates(numbers):
    unique_numbers = []

    for number in numbers:
        if number not in unique_numbers:
                unique_numbers.append(number)

    return unique_numbers

numbers = [10, 20, 10, 30, 20, 40, 50, 30]

result=remove_duplicates(numbers)
print(result)