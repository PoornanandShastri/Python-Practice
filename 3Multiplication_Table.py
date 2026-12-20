# Exercise 3 — Multiplication Table

# Write a function multiplication_table(number).

# Requirements:
# - Print the multiplication table from 1 to 10.
# - Use a loop.
# - Return nothing; only print the table.

# Example for 5:
# 5 x 1 = 5
# 5 x 2 = 10
# ...
# 5 x 10 = 50

class Multiploication:
    def multiplication_table(self,number):
        for i in range(1,11):
            print(f'{number} * {i} = {i*number}')

table=Multiploication()
table.multiplication_table(5)