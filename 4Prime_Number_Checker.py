# Return True if the number is prime; otherwise False.

# Requirements:
# - Handle numbers less than 2.
# - Don't use external libraries.
# - Avoid checking unnecessary divisors.

def is_prime(number):
    if number < 2:
        return False
    i = 2
    while i < number: 
        if number % i == 0:
            return False
        i+=1
    return True

rm=is_prime()
print(rm)