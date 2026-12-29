from datetime import date, timedelta
from typing import Callable

import unittest_print
from Company import Company
from Employee import Employee, get_age
from custom_exceptions import (
    EmployeeAlreadyExists,
    EmployeeNotFoundError,
    InvalidAgeError,
)


def __make_employee(
    employee_id: int,
    name: str,
    department: str,
    salary: int,
) -> Employee:
    return Employee(
        id=employee_id,
        name=name,
        birthdate=date(1990, 1, 1),
        department=department,
        salary=salary,
    )


def __raises(
    exception_type: type[Exception],
    function: Callable[..., object],
    *args: object,
    **kwargs: object,
) -> bool:
    result = False
    try:
        function(*args, **kwargs)
    except exception_type:
        result = True
    return result


employee_1 = __make_employee(1, "Alice", "Engineering", 5000)
employee_2 = __make_employee(2, "Bob", "Sales", 4000)
employee_3 = __make_employee(3, "Carol", "Engineering", 6000)
company = Company()

unittest_print.print_test("empty employee list", [], company.get_all_employees())
unittest_print.print_test("empty departments", [], company.get_departments())
unittest_print.print_test("empty salary budget", 0, company.salary_budget())
unittest_print.print_test("missing employee returns None", None, company.get_employee(1))

company.add_employee(employee_1)
company.add_employee(employee_2)
company.add_employee(employee_3)
unittest_print.print_test(
    "employee can be found by ID",
    employee_2,
    company.get_employee(2),
)
unittest_print.print_test(
    "duplicate employee ID raises custom exception",
    True,
    __raises(EmployeeAlreadyExists, company.add_employee, employee_1),
)
unittest_print.print_test(
    "all employees are returned",
    sorted([employee_1, employee_2, employee_3], key=lambda employee: employee.id),
    sorted(company.get_all_employees(), key=lambda employee: employee.id),
)
unittest_print.print_test(
    "employees can be selected by department",
    sorted([employee_1, employee_3], key=lambda employee: employee.id),
    sorted(
        company.get_employees_department("Engineering"),
        key=lambda employee: employee.id,
    ),
)
unittest_print.print_test(
    "unknown department has no employees",
    [],
    company.get_employees_department("Support"),
)
unittest_print.print_test(
    "departments are returned once",
    sorted(["Engineering", "Sales"]),
    sorted(company.get_departments()),
)
unittest_print.print_test("salary budget is summed", 15000, company.salary_budget())
unittest_print.print_test("remove returns removed employee", employee_2, company.remove_employee(2))
unittest_print.print_test(
    "removed employee is no longer found",
    None,
    company.get_employee(2),
)
unittest_print.print_test("salary budget updates after removal", 11000, company.salary_budget())
unittest_print.print_test(
    "removing unknown employee raises custom exception",
    True,
    __raises(EmployeeNotFoundError, company.remove_employee, 2),
)
unittest_print.print_test(
    "department list updates after removal",
    sorted(["Engineering"]),
    sorted(company.get_departments()),
)
unittest_print.print_test(
    "department index updates after removal",
    [employee_1, employee_3],
    sorted(
        company.get_employees_department("Engineering"),
        key=lambda employee: employee.id,
    ),
)
company.remove_employee(1)
unittest_print.print_test(
    "department index keeps remaining employees",
    [employee_3],
    company.get_employees_department("Engineering"),
)
unittest_print.print_test(
    "department remains while it has employees",
    ["Engineering"],
    company.get_departments(),
)
company.remove_employee(3)
unittest_print.print_test(
    "empty department is removed from the index",
    [],
    company.get_departments(),
)
unittest_print.print_test(
    "removed department has no employees",
    [],
    company.get_employees_department("Engineering"),
)

today = date.today()
unittest_print.print_test(
    "age is calculated before birthday",
    29,
    get_age(today.replace(year=today.year - 30) + timedelta(days=1)),
)
too_young_birthdate = today.replace(year=today.year - Employee.MIN_AGE + 1)
too_old_birthdate = today.replace(year=today.year - Employee.MAX_AGE - 1)
unittest_print.print_test(
    "underage employee raises custom exception",
    True,
    __raises(
        InvalidAgeError,
        Employee,
        id=4,
        name="Young",
        birthdate=too_young_birthdate,
        department="Engineering",
        salary=1000,
    ),
)
unittest_print.print_test(
    "overage employee raises custom exception",
    True,
    __raises(
        InvalidAgeError,
        Employee,
        id=5,
        name="Old",
        birthdate=too_old_birthdate,
        department="Engineering",
        salary=1000,
    ),
)

unittest_print.print_results()
