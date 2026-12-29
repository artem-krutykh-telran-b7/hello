from functools import reduce

from Employee import Employee
from custom_exceptions import EmployeeAlreadyExists, EmployeeNotFoundError


class Company:
    def __init__(self) -> None:
        self.__employees: dict[int, Employee] = {}
        self.__employees_by_department: dict[str, dict[int, Employee]] = {}

    def add_employee(self, employee: Employee) -> None:
        if employee.id in self.__employees:
            raise EmployeeAlreadyExists(employee.id)
        self.__employees[employee.id] = employee
        if employee.department not in self.__employees_by_department:
            self.__employees_by_department[employee.department] = {}
        self.__employees_by_department[employee.department][employee.id] = employee

    def get_employee(self, employee_id: int) -> Employee | None:
        return self.__employees.get(employee_id)

    def remove_employee(self, employee_id: int) -> Employee:
        if employee_id not in self.__employees:
            raise EmployeeNotFoundError(employee_id)
        employee = self.__employees.pop(employee_id)
        department_employees = self.__employees_by_department[employee.department]
        department_employees.pop(employee_id)
        if not department_employees:
            self.__employees_by_department.pop(employee.department)
        return employee

    def get_all_employees(self) -> list[Employee]:
        return list(self.__employees.values())

    def get_employees_department(self, department: str) -> list[Employee]:
        employees = self.__employees_by_department.get(department, {})
        return list(employees.values())

    def get_departments(self) -> list[str]:
        return list(self.__employees_by_department)

    def salary_budget(self) -> int:
        return reduce(
            lambda total, employee: total + employee.salary,
            self.__employees.values(),
            0,
        )
