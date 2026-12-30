from dataclasses import dataclass
from datetime import date
from typing import ClassVar

from custom_exceptions import InvalidAgeError


def get_age(birthdate: date) -> int:
    current = date.today()
    age = current.year - birthdate.year - (
        (current.month, current.day) < (birthdate.month, birthdate.day)
    )
    return age


@dataclass(eq=False, kw_only=True, frozen=True)
class Person:
    MIN_AGE: ClassVar[int] = 0
    MAX_AGE: ClassVar[int] = 120
    id: int
    name: str
    birthdate: date

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Person):
            return NotImplemented
        return self.id == other.id

    def __lt__(self, other: object) -> bool:
        if not isinstance(other, Person):
            return NotImplemented
        return self.id < other.id

    def __hash__(self) -> int:
        return hash(self.id)

    def __post_init__(self) -> None:
        age = get_age(self.birthdate)
        if age < type(self).MIN_AGE or age > type(self).MAX_AGE:
            raise InvalidAgeError(age, type(self).MIN_AGE, type(self).MAX_AGE)
