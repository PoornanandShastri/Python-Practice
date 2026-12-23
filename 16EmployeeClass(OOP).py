# 1. Class attributes and instance attributes.
# 2. Constructor (__init__).
# 3. Instance methods.
# 4. Creating multiple employee objects.
# 5. Accessing and modifying object attributes.

class Employee:
    def __init__(self,employee_id,name,	department,	salary):
        self.employee_id=employee_id
        self.name=name
        self.department=department
        self.salary=salary

    def display_details(self):
        print(f"Employee id:{self.employee_id}")
        print(f"Name:{self.name}")
        print(f"Department:{self.department}")
        print(f"Salary:{self.salary}")

emp1 = Employee(101,"Amit","IT",45000)
emp2 = Employee(102,"Neha" ,"HR",45000)

emp1.display_details()
emp2.display_details()