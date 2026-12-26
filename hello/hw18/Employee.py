from dataclasses import dataclass
from datetime import date
from typing import ClassVar

from Person import Person
from custom_exceptions import InvalidAgeError


def get_age(birthdate: date) -> int:
    current = date.today()
    age = current.year - birthdate.year - (
        (current.month, current.day) < (birthdate.month, birthdate.day)
    )
    return age


@dataclass
class Employee(Person):
    MIN_AGE: ClassVar[int] = 18
    MAX_AGE: ClassVar[int] = 75
    department: str
    salary: int

    def __post_init__(self) -> None:
        age = get_age(self.birthdate)
        if age < self.MIN_AGE or age > self.MAX_AGE:
            raise InvalidAgeError(age)
