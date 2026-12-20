# Employee Filtering
# Given:
# employees

# Write a function:
# def filter_employees(employees):    ...


# Requirements:
# 1. Return only employees belonging to the IT department.
# 2. Their salary must be greater than 50,000.
# 3. Return a list of dictionaries.
# 4. Don't modify the original list.
# Expected result:
# [    {"name": "Raj", "salary": 80000, "department": "IT"},    
#       {"name": "Priya", "salary": 55000, "department": "IT"}
# ]


employees = [
    {"name": "Amit", "salary": 45000, "department": "IT"},
    {"name": "Neha", "salary": 65000, "department": "HR"},
    {"name": "Raj", "salary": 80000, "department": "IT"},
    {"name": "Priya", "salary": 55000, "department": "IT"}
]

def filter_employees(employees):
    emp=[employee for employee in employees if employee["department"]=='IT' and employee["salary"] > 50000]

    return emp

result_dict=filter_employees(employees)
print(result_dict)