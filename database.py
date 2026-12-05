
import sqlite3


class Database:

    def __init__(self, db_name="employee.db"):
        self.connection = sqlite3.connect(db_name)
        self.create_table()

    def get_records(self):
        cursor = self.connection.execute(
            "SELECT * FROM employees"
        )
        return cursor.fetchall()

    def create_table(self):
        query = """
        CREATE TABLE IF NOT EXISTS employees (
            employee_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            employee_type TEXT NOT NULL,
            extra_details TEXT
        )
        """
        self.connection.execute(query)
        self.connection.commit()

    def insert_record(self, employee):
        details = employee.display_details()

        employee_type = type(employee).__name__

        extra_details = details.get(
            "programming_language",
            details.get("team_size")
        )

        query = """
        INSERT INTO employees
        (employee_id, name, email, employee_type, extra_details)
        VALUES (?, ?, ?, ?, ?)
        """

        self.connection.execute(
            query,
            (
                details["id"],
                details["name"],
                details["email"],
                employee_type,
                extra_details
            )
        )

        self.connection.commit()
