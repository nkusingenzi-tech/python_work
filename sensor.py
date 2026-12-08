class Employee:
    def __init__(self, id, salary, department=None):
        self.id = id
        self.salary = salary
        self.department = department


def read_int(prompt, default=0):
    try:
        value = input(prompt).strip()
        if value == "":
            return default
        return int(value)
    except (EOFError, ValueError):
        return default


def read_text(prompt, default=None):
    try:
        value = input(prompt).strip()
        if value == "":
            return default
        return value
    except EOFError:
        return default


def main():
    employee_id = read_int("Enter employee ID: ", default=0)
    salary = read_int("Enter salary: ", default=0)
    department = read_text("Enter department (press Enter to leave blank): ")

    employee = Employee(employee_id, salary, department)
    print(employee.salary)
    print(employee.department)


if __name__ == "__main__":
    main()