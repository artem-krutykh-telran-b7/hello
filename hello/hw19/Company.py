from dataclasses import replace
from functools import reduce
from typing import Callable

from Employee import Employee
from Person import get_age
from WageEmployee import WageEmployee
from custom_exceptions import (
    EmployeeAlreadyExists,
    EmployeeAlreadyInDepartment,
    EmployeeNotFoundError,
    EmployeeTypeError,
)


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
            lambda total, employee: total + employee.compute_salary(),
            self.__employees.values(),
            0,
        )

    def find_employees(
        self,
        predicate: Callable[[Employee], bool],
    ) -> list[Employee]:
        return [
            employee
            for employee in self.__employees.values()
            if predicate(employee)
        ]

    def update_salary(
        self,
        employee_id: int,
        *,
        salary: int | None = None,
        wage: int | None = None,
        hours: int | None = None,
    ) -> None:
        if employee_id not in self.__employees:
            raise EmployeeNotFoundError(employee_id)
        employee = self.__employees[employee_id]

        if wage is not None or hours is not None:
            if not isinstance(employee, WageEmployee):
                raise EmployeeTypeError(employee_id)
            updated_employee = replace(
                employee,
                salary=employee.salary if salary is None else salary,
                wage=employee.wage if wage is None else wage,
                hours=employee.hours if hours is None else hours,
            )
        elif salary is not None:
            updated_employee = replace(employee, salary=salary)
        else:
            return

        self.__employees[employee_id] = updated_employee
        self.__employees_by_department[employee.department][employee_id] = (
            updated_employee
        )

    def update_department(self, employee_id: int, department: str) -> None:
        if employee_id not in self.__employees:
            raise EmployeeNotFoundError(employee_id)
        employee = self.__employees[employee_id]
        if employee.department == department:
            raise EmployeeAlreadyInDepartment(employee_id, department)

        updated_employee = replace(employee, department=department)
        self.__employees[employee_id] = updated_employee
        old_department_employees = self.__employees_by_department[
            employee.department
        ]
        old_department_employees.pop(employee_id)
        if not old_department_employees:
            self.__employees_by_department.pop(employee.department)
        if department not in self.__employees_by_department:
            self.__employees_by_department[department] = {}
        self.__employees_by_department[department][employee_id] = updated_employee

    def get_employees_age(
        self,
        from_age: int,
        to_age: int,
    ) -> list[Employee]:
        return [
            employee
            for employee in self.__employees.values()
            if from_age <= get_age(employee.birthdate) <= to_age
        ]

    def get_employees_month(self, month: int) -> list[Employee]:
        return [
            employee
            for employee in self.__employees.values()
            if employee.birthdate.month == month
        ]
