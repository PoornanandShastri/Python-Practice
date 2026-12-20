# Exercise 1 — Employee Salary Calculator

# Write a program that accepts:
# - Employee name
# - Basic salary
# - HRA
# - Bonus
# Calculate gross salary.

# Requirements:
# - Store values in appropriate variables.
# - Calculate gross salary = basic + HRA + bonus.
# - Print employee name and gross salary.
# - Format salary to 2 decimal places.

class Employee:
    def __init__(self, name, basic_salary, hra,bonus):
        self.name= name
        self.basic_salary =basic_salary
        self.hra=hra
        self.bonus=bonus

    def calculate_salary(self):
        gross_salary = self.basic_salary + self.hra + self.bonus

        return gross_salary

emp1=Employee("Rahul",50000,10000,5000)

salary=emp1.calculate_salary()

print(f'Employee: {emp1.name}') 
print(f'Gross Salary: {salary: .2f}')



