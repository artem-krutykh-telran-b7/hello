class EmployeeNotFoundError(KeyError):
    def __init__(self, employee_id: int) -> None:
        super().__init__(f"Employee with ID {employee_id} does not exist")


class EmployeeAlreadyExists(ValueError):
    def __init__(self, employee_id: int) -> None:
        super().__init__(f"Employee with ID {employee_id} already exists")


class InvalidAgeError(ValueError):
    def __init__(self, age: int, min_age: int, max_age: int) -> None:
        if min_age > max_age:
            min_age, max_age = max_age, min_age
        super().__init__(f"Age {age} should be in range [{min_age}, {max_age}]")


class EmployeeTypeError(TypeError):
    def __init__(self, employee_id: int) -> None:
        super().__init__(
            f"Employee with ID {employee_id} is not a WageEmployee"
        )


class EmployeeAlreadyInDepartment(ValueError):
    def __init__(self, employee_id: int, department: str) -> None:
        super().__init__(
            f"Employee with ID {employee_id} already works in {department}"
        )
