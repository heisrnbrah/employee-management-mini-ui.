
from employee import Employee
from developer import Developer
from manager import Manager
from database import Database


db = Database()

db.insert_record(Employee(101, "John", "john@example.com"))
db.insert_record(Developer(201, "Peter", "peter@example.com", "Python"))
db.insert_record(Manager(301, "David", "david@example.com", 5))


for record in db.get_records():
    print(record)
