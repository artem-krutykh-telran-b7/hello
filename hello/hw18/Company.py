from Employee import Employee
from custom_exceptions import EmployeeAlreadyExists, EmployeeNotFoundError


class Company:
    def __init__(self) -> None:
        self.__employees: dict[int, Employee] = {}

    def add_employee(self, employee: Employee) -> None:
        if employee.id in self.__employees:
            raise EmployeeAlreadyExists(employee.id)
        self.__employees[employee.id] = employee

    def get_employee(self, employee_id: int) -> Employee | None:
        return self.__employees.get(employee_id)

    def remove_employee(self, employee_id: int) -> Employee:
        if employee_id not in self.__employees:
            raise EmployeeNotFoundError(employee_id)
        return self.__employees.pop(employee_id)

    def get_all_employees(self) -> list[Employee]:
        return list(self.__employees.values())

    def get_employees_department(self, department: str) -> list[Employee]:
        return [
            employee
            for employee in self.__employees.values()
            if employee.department == department
        ]

    def get_departments(self) -> list[str]:
        return list(dict.fromkeys(
            employee.department for employee in self.__employees.values()
        ))

    def salary_budget(self) -> int:
        return sum(employee.salary for employee in self.__employees.values())
