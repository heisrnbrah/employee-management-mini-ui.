
class Employee:
    def __init__(self, employee_id, name, email):
        self.employee_id = employee_id
        self.name = name
        self.email = email

    def display_details(self):
        return {
            "id": self.employee_id,
            "name": self.name,
            "email": self.email
        }
