"""

Classes  -  Template
Object  -  Instance of the class

"""


class Student:
    colleg_year = 2

    def printDetails(self):
        return f"First name is: {self.firstName}. Branch is: {self.branch}. Age is: {self.age}"

    pass # Pass means nothing is passed

debjit = Student()
rohan = Student()

debjit.firstName = "Debjit"
debjit.branch = "ECE"
debjit.age = 21

rohan.firstName = "Rohan"
rohan.branch = "CSE"
rohan.age = 20

print(debjit, rohan)
print(debjit.__dict__)

print(debjit.firstName, rohan.age)

print(rohan.printDetails())

# With constructor

class Employee:
    company = "ABC" # Class Attribute

    def __init__(self, name, salary, department):
        self.name = name
        self.salary = salary
        self.department = department
        self.company = self.company

    
employee1 = Employee("Alice", 25, 75000)
employee2 = Employee("Bob", 30, 90000)

print(employee1.__dict__, employee2.__dict__)


# Methods

class Car:
    company = "TATA"

    def __init__(self, type, model) -> None: # Instance methods operate on individual object data
        self.type = type
        self.model = model

    def display(self): ## Instance method
        print(f"Car details: {self.company} | {self.type} | {self.model}\n")
    
    @classmethod # Class methods operate on class-level data
    def update_company(cls, company):
        cls.company = company

    @staticmethod # Static methods don't receive self or cls automatically
    def is_four_wheeler(type):
        return type == "four-wheeler"