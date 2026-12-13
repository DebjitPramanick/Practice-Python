# Python provides the dataclasses module, which includes a @dataclass decorator.

from dataclasses import asdict, dataclass, field, replace

@dataclass
class Employee:
    name: str
    age: int
    salary: float
    department: str


employee = Employee(
    name="Alice",
    age=25,
    salary=75000,
    department="Engineering"
)

print(employee)

# With default values

@dataclass
class Car:
    company: str
    model: str
    type: str = "four-wheeler"

car1 = Car("Hyundai", "i10")

print(car1)

# Default for mutable data types

@dataclass
class User:
    name: str
    skills: list[str] = field(default_factory=list)
    roles: list[str] = field(default_factory=lambda : ["Contributor"])

user1 = User("Alex", skills=["Python"])
user2 = User("William", roles=["Contributor", "Admin"])

print(user1)
print(user2)

# Frozen class

@dataclass(frozen=True)
class Pen:
    color: str
    price: int

pen1 = Pen("red", 10)

print(pen1)
# pen1.color = "green" # Will throw error


# Utilities

print(asdict(pen1)) # Converts to dict

updated_pen1 = replace(pen1, price = 15) # Creates a new dataclass instance with selected fields replaced
print(asdict(updated_pen1))



