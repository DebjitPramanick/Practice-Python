# A decorator is a function that takes another function as an argument, adds or modifies its behaviour, and returns a function.

from functools import wraps
from textwrap import wrap


def greet():
    print("Hello!")


def decorator_v1(func):
    def wrapper():
        print("Before function execution")
        func()
        print("After function execution")

    return wrapper


greet = decorator_v1(greet)

greet()

# '@' syntax of decorator

@decorator_v1
def greet_morning():
    print("Good morning!")

greet_morning()

# With *args and **kwargs in Decorators

def decorator_v2(func):
    @wraps(func) # To reference original function when accessing __name__
    def wrapper(*args, **kwargs):
        print("Before function execution")
        result = func(*args, **kwargs)
        print("After function execution")
        return result

    return wrapper

@decorator_v2
def greet_with_name(name):
    result = f"Hello {name}, good morning!"
    print(result)
    return result

res = greet_with_name("Debjit")
print("Has the name!" if "Debjit" in res else "Name is missing!")

# Decorators with Arguments

def repeat(times):

    def decorator(func, *args, **kwargs):
        @wraps(func)
        def wrapper():
            for _ in range(times):
                func(*args, **kwargs)

        return wrapper

    return decorator

@repeat(10)
def greet():
    print("Hello")

greet()