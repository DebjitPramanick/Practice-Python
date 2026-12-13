# PyDataKit - Data utility module

'''
Build a reusable utility library that can process employee records, 
perform data transformations, validate inputs, generate statistics 
and produce reports.
'''



from datetime import datetime
from functools import wraps
from typing import Any
from queue import PriorityQueue

def logger(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Executing {func.__name__}")
        return func(*args, **kwargs)

    return wrapper

@logger
def display_output(label, data):
    print(f"{"\u2500"*40}\n{label}\n{"\n".join(data)}\n{"\u2500"*40}")

@logger
def filter_data(data, condition):
    return [item for item in data if condition(item)]

@logger
def generate_list_by_field(data, field):
    return [item[field] for item in data]

@logger
def get_highest_paid_employees(data, n_top_employees = 3):
    pq = PriorityQueue[Any]()
    results = []

    for item in data:
        pq.put((item["salary"], item))
        
        if pq.qsize() > n_top_employees:
            pq.get()

    while not pq.empty():
        _, employee = pq.get()
        results.append(employee)
    
    return results

@logger
def count_employees_by_location(data):
    result = {}

    for employee in data:
        location = employee["location"]
        locationKey = f"{location["city"]}, {location["country"]}"
        if locationKey not in result:
            result[locationKey] = 0

        result[locationKey] += 1

    return result

@logger
def find_employee_duration(**kwargs):
    data = kwargs.get("data")
    employee_id = kwargs.get("id")

    if employee_id is None:
        raise ValueError("Please provide an employee ID")

    employee = next(
        (item for item in data if item["id"] == employee_id),
        None
    )

    if employee is None:
        raise ValueError(f"Employee with ID {employee_id} not found")

    joining_year = employee.get("joining_year")

    current_year = datetime.now().year
    duration = current_year - joining_year

    print(f"{employee["name"]} (ID: {employee["id"]}) worked in this organization for {duration} years.")

    return duration

