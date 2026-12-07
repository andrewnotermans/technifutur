from dataclasses import dataclass

@dataclass
class Student:
    name: str
    house: str


print(Student("Harry Potter", "Griffindor"))