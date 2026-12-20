# Exercise 2 — Number Classification
# Write a function classify_number(number).

# Return:
# - "Positive Even" for positive even numbers.
# - "Positive Odd" for positive odd numbers.
# - "Negative" for negative numbers.
# - "Zero" for zero.
# Test the function with at least 5 inputs.
# Use for loop for test and pass multiple inputs

class Classification:
    def __init__(self):
        pass
    def classify_number(self,number):
        if number == 0:
            return 'Zero'
        if number < 0:
            return "Negative"
        if number > 0 and number%2 == 0:
            return "Positive Even"
        else:
            return "Positive Odd"

c1=Classification()
result=c1.classify_number(2)
print(result)

for number in [-5, 0, 2, 7, 10]:
    print(number, c1.classify_number(number))

