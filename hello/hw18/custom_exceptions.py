class EmployeeNotFoundError(KeyError):
    def __init__(self, employee_id: int) -> None:
        super().__init__(f"Employee with ID {employee_id} does not exist")


class EmployeeAlreadyExists(ValueError):
    def __init__(self, employee_id: int) -> None:
        super().__init__(f"Employee with ID {employee_id} already exists")


class InvalidAgeError(ValueError):
    def __init__(self, age: int) -> None:
        super().__init__(f"Age {age} is outside the allowed range")
