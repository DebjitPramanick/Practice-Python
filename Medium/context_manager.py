# A context manager is an object that defines what should happen when entering and exiting a particular block of code.

# Opening a file using "with" syntax

from contextlib import contextmanager
from sqlite3 import connect


with open("employees.txt", "r") as file:
    content = file.read()
    print(content)


# Internally how it works

class MyContextManager:

    def __enter__(self):
        print("Entering context")
        return self

    def __exit__(self, exc_type, exc_value, traceback):

        if exc_type: # Handling exception
            print("Exception:", exc_value)

        print("Exiting context")


with MyContextManager() as manager:
    print("Inside context")


# Using contextlib

@contextmanager
def my_context_manager():
    print("Entering context")
    # Code before yield executes when entering the context.

    try:
        yield # yield transfers control to the with block.

        # Code after yield executes when leaving the context.
    finally:
        # finally ensures cleanup happens even if an exception occurs.
        print("Exiting context")

with my_context_manager():
    print("Inside context")

# Real word usage

@contextmanager
def db_connection():
    print("\nCreating DB connection...")

    connection = None

    print("DB connected")

    try:
        yield connection
    finally:
        print("DB connection closed\n")

with db_connection() as db:
    print("Executing DB operation")

# NOTE: for async function use asynccontextmanager