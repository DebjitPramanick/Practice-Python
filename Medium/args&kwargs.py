
'''
*args allows a function to accept any number of positional arguments as tuple
**kwargs allows a function to accept any number of keyword arguments (key-value pairs) as dictionary
'''

def printFunc(a, b, c, d):
    print(a, b, c, d)

printFunc("Debjit", "Rohan", "Harry", "Naruto")



def printFunc2(*args, **kwargs):
    for i in args:
        print(i)
    for k, v in kwargs.items():
        print(f"Key: {k} Value: {v}")

res = ["Debjit", "Rohan", "Harry", "Naruto"]

kwRes = {"Debjit": "Programmer", "Harry": "Tester", "Michael": "Dancer"}

printFunc2(*res, **kwRes)

def add_numbers(*numbers):
    return sum(numbers)

print(add_numbers(10, 14, 5))
    
def create_user(**kwargs):
    print(kwargs)

create_user(
    name="Debjit",
    age=26,
    role="Developer"
)