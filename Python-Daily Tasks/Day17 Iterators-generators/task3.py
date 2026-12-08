def filter_positive(numbers):
    for num in numbers:
        if num > 0:
            yield num

# Test
for value in filter_positive([3, -1, 7, -9, 0, 5, -2]):
    print(value)