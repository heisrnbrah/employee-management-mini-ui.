
from employee import Employee
from developer import Developer
from manager import Manager


employees = [
    Employee(101, "John", "john@example.com"),
    Developer(201, "Peter", "peter@example.com", "Python"),
    Manager(301, "David", "david@example.com", 5)
]


for employee in employees:
    print(employee.display_details())
