# An iterator is an object that allows you to access elements of an iterable one at a time.

numbers = [10, 20, 30]

iterator = iter(numbers)

print(next(iterator))  # 10
print(next(iterator))  # 20
print(next(iterator))  # 30
print(next(iterator))  # StopIteration exception

# A generator is a special type of iterator that generates values lazily, one at a time, instead of storing all values in memory.

def get_numbers():
    yield 1
    yield 2
    yield 3
    yield 4
    yield 5

numbers = get_numbers()

numbers = get_numbers()

print(next(numbers))  # 1
print(next(numbers))  # 2
print(next(numbers))  # 3

# Generator Expressions

scores = (x * x for x in range(1, 6))

print(scores)
# <generator object ...>

print(next(scores))  # 1
print(next(scores))  # 4
print(next(scores))  # 9
