
from employee import Employee


class Manager(Employee):

    def __init__(self, employee_id, name, email, team_size):
        super().__init__(employee_id, name, email)
        self.team_size = team_size

    def display_details(self):
        details = super().display_details()
        details["team_size"] = self.team_size
        return details
