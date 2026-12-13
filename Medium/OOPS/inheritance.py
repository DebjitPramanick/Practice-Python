class Employee:
    def __init__(self, name, department, salary):
        self.name = name
        self.department = department
        self.salary = salary

    def printDetails(self):
        print(f"First name is: {self.name}. Branch is: {self.department}. Salary is: {self.salary}.")


class Programmer(Employee):
    def set_lang(self, lang):
        self.lang = lang

    def printProg(self):
        print(f"{self.name} is a programmer. He is expert in {self.lang}")


employee1 = Employee("Alex", "Marketing", 30000)
employee2 = Programmer("Rick", "Engineering", 60000)

employee2.set_lang("Python")

employee2.printProg()
employee1.printDetails()

# using Super

class SDE(Employee):
    def __init__(self, name, department, salary, specialization):
        super().__init__(name, salary, department) # super().__init__() calls the parent class initializer.
        self.specialization = specialization
    
    def printDetails(self): # Method overriding
        print(f"First name is: {self.name}. Branch is: {self.department}. Salary is: {self.salary}. Specialized in: {self.specialization}")

employee3 = SDE("Kevin", "Engineering", 100000, "Frontend")
employee3.printDetails()