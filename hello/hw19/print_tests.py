from dataclasses import replace
from datetime import date, timedelta
from typing import Callable

import unittest_print
from Company import Company
from Employee import Employee
from Person import get_age
from WageEmployee import WageEmployee
from custom_exceptions import (
    EmployeeAlreadyInDepartment,
    EmployeeNotFoundError,
    EmployeeTypeError,
)


today = date.today()
employees = [
    Employee("Audit", 10000, id=1, name="Alice", birthdate=date(2000, 1, 1)),
    WageEmployee(
        "Development",
        20000,
        id=2,
        name="Bob",
        birthdate=date(1995, 10, 15),
        wage=100,
        hours=10,
    ),
    Employee(
        "Audit",
        15000,
        id=3,
        name="Carol",
        birthdate=date(1985, 12, 24),
    ),
]


def __exception_type(function: Callable[[], object]) -> type[Exception] | None:
    exception_type = None
    try:
        function()
    except Exception as error:
        exception_type = type(error)
    return exception_type


company = Company()
for employee in employees:
    company.add_employee(employee)

unittest_print.print_test(
    "salary range predicate finds matching employees",
    sorted([employees[0], employees[2]]),
    sorted(
        company.find_employees(
            lambda employee: 10000 <= employee.salary <= 15000
        )
    ),
)
unittest_print.print_test(
    "predicate with no matches returns empty list",
    [],
    company.find_employees(lambda employee: employee.salary > 50000),
)
unittest_print.print_test(
    "missing employee update raises not found",
    EmployeeNotFoundError,
    __exception_type(lambda: company.update_salary(99, salary=1)),
)
unittest_print.print_test(
    "updating regular employee salary",
    None,
    company.update_salary(1, salary=12000),
)
unittest_print.print_test(
    "regular employee salary changed",
    12000,
    company.get_employee(1).salary if company.get_employee(1) else None,
)
unittest_print.print_test(
    "salary update is reflected in department index",
    12000,
    company.get_employees_department("Audit")[0].salary,
)
unittest_print.print_test(
    "wage or hours on regular employee raises type error",
    EmployeeTypeError,
    __exception_type(lambda: company.update_salary(1, wage=200)),
)
unittest_print.print_test(
    "update wage employee salary, wage and hours",
    None,
    company.update_salary(2, salary=22000, wage=150, hours=20),
)
updated_wage_employee = company.get_employee(2)
unittest_print.print_test(
    "wage employee total salary uses updated values",
    25000,
    updated_wage_employee.compute_salary() if updated_wage_employee else None,
)
company.update_salary(2, wage=175)
unittest_print.print_test(
    "updating wage preserves hours",
    25500,
    company.get_employee(2).compute_salary()
    if company.get_employee(2)
    else None,
)
company.update_salary(2, hours=15)
unittest_print.print_test(
    "updating hours preserves wage",
    24625,
    company.get_employee(2).compute_salary()
    if company.get_employee(2)
    else None,
)
unittest_print.print_test(
    "salary budget uses polymorphic salary calculation",
    51625,
    company.salary_budget(),
)
unittest_print.print_test(
    "missing employee department update raises not found",
    EmployeeNotFoundError,
    __exception_type(lambda: company.update_department(99, "QA")),
)
unittest_print.print_test(
    "moving employee to existing department",
    None,
    company.update_department(2, "Audit"),
)
unittest_print.print_test(
    "department change updates employee",
    "Audit",
    company.get_employee(2).department if company.get_employee(2) else None,
)
unittest_print.print_test(
    "department index includes moved employee",
    sorted(
        [
            replace(employees[0], salary=12000),
            replace(updated_wage_employee, department="Audit"),
            employees[2],
        ]
    ),
    sorted(company.get_employees_department("Audit")),
)
unittest_print.print_test(
    "department index contains updated employee values",
    [(1, 12000, 12000), (2, 22000, 24625), (3, 15000, 15000)],
    sorted(
        (employee.id, employee.salary, employee.compute_salary())
        for employee in company.get_employees_department("Audit")
    ),
)
unittest_print.print_test(
    "moving to the same department raises custom exception",
    EmployeeAlreadyInDepartment,
    __exception_type(lambda: company.update_department(2, "Audit")),
)
unittest_print.print_test(
    "old empty department is removed",
    [],
    company.get_employees_department("Development"),
)
unittest_print.print_test(
    "missing department disappears from department list",
    ["Audit"],
    company.get_departments(),
)
today_birthday = date(today.year - 30, today.month, today.day)
age_30_employee = Employee(
    "QA",
    8000,
    id=4,
    name="Dina",
    birthdate=today_birthday,
)
company.add_employee(age_30_employee)
unittest_print.print_test(
    "closed age range includes both bounds",
    sorted([age_30_employee]),
    sorted(company.get_employees_age(30, 30)),
)
unittest_print.print_test(
    "age range with no matching employees returns empty list",
    [],
    company.get_employees_age(100, 110),
)
unittest_print.print_test(
    "employees can be found by birth month",
    sorted([employees[2], age_30_employee]),
    sorted(company.get_employees_month(today.month)),
)
unittest_print.print_test(
    "invalid month returns no employees",
    [],
    company.get_employees_month(13),
)
unittest_print.print_test(
    "age helper accounts for birthday not yet reached",
    29,
    get_age(today.replace(year=today.year - 30) + timedelta(days=1)),
)

unittest_print.print_results()
