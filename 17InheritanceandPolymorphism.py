# Requirements:
# 1. Create a parent class called Employee.
# 2. Add employee_id, name, and salary attributes.
# 3. Create a child class called Manager that inherits from Employee.
# 4. Add one additional attribute to Manager: team_size.
# 5. Both classes should have a display_details() method.
# 6. Override display_details() in Manager to display all employee details plus team size.
# 7. Create one Employee object and one Manager object.


class Employee:
    def __init__(self, employee_id,name,salary):
        self.employee_id=employee_id
        self.name= name
        self.salary= salary

    def display_details(self):
        print(f"Employee id:{self.employee_id}")
        print(f"Name:{self.name}")
        print(f"Salary:{self.salary}")


class Manager(Employee):
    def __init__(self, employee_id,name, salary,team_size):
            
            super().__init__(employee_id,name, salary)
            self.team_size=team_size

    def display_details(self):
        print(f"Employee id:{self.employee_id}")
        print(f"Name:{self.name}")
        print(f"Salary:{self.salary}")
        print(f"Team size:{self.team_size}")


emp1=Employee(101,"Amit",45000)
emp1.display_details()
print("---------------")
mngr1=Manager(102,"Neha",45000,10)
mngr1.display_details()


emp = Manager(103, "Raj", 70000, 8)
print(type(emp1))