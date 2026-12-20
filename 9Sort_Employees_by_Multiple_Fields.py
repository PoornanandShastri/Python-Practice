# Task: Write a function sort_employees(employees) with these requirements:
# 1. Sort employees by department in ascending alphabetical order.
# 2. Within each department, sort by salary in descending order.
# 3. Use sorted() and a lambda.
# 4. Do not modify the original list.
employees = [
    {"name": "Amit", "salary": 45000, "department": "IT"},
    {"name": "Neha", "salary": 65000, "department": "HR"},
    {"name": "Raj", "salary": 80000, "department": "IT"},
    {"name": "Priya", "salary": 55000, "department": "IT"}
]

def sort_employees(employees):
    emp= sorted(employees ,key= lambda employee : ( employee['department'],- employee["salary"]))
    return emp

emp1= sort_employees(employees)
print(emp1)