# List comprehension

numbers = [1, 2, 3, 4, 5]

# Transformation
squares = [num ** 2 for num in numbers]

print(squares)

# Filtering
even_numbers = [num for num in numbers if num % 2 == 0]

print(even_numbers)

# Conditional expressions

result = [
    "Even" if num%2 == 0 else "Odd"
    for num in numbers
]

print(result)

# Dictionary comprehension

names = ["Alice", "Bob", "Charlie"]
ages = [25, 30, 35]

# Create a dictionary from two lists

merged = {
    name: age
    for name, age in zip(names, ages)
}

print(merged)

# Transform

prices = {
    "laptop": 50000,
    "phone": 20000,
    "tablet": 30000
}

discounted_price = {
    product: price * 0.3
    for product, price in prices.items()
}

print(discounted_price)

# Filtering

filtered = {
    name: age
    for name, age in zip(names, ages)
    if age >= 30
}

print(filtered)

# Nested Comprehensions

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

flattened = [
    num
    for row in matrix
    for num in row
]

print(flattened)