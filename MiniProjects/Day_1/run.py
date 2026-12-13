


import PyDataKit
from data import employees

engineering_employees = PyDataKit.filter_data(employees, lambda employee: employee["department"] == "Engineering")
engineering_employees_names = PyDataKit.generate_list_by_field(engineering_employees, "name")

PyDataKit.display_output("Engineering employees:", engineering_employees_names)

top_three_highest_paid_employees = PyDataKit.get_highest_paid_employees(employees, 3)
top_three_highest_paid_employees_names = PyDataKit.generate_list_by_field(top_three_highest_paid_employees, "name")

PyDataKit.display_output("Top 3 highest paid employees:", top_three_highest_paid_employees_names)

number_of_employees_by_location = PyDataKit.count_employees_by_location(employees)

print(number_of_employees_by_location)

PyDataKit.find_employee_duration(data=employees, id=114)
PyDataKit.find_employee_duration(data=employees, id=115)
PyDataKit.find_employee_duration(data=employees, id=116)
