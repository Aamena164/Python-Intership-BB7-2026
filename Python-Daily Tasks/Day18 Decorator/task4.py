def only_positive(func):
    def wrapper(a, b):
        if a < 0 or b < 0:
            print("Negative input not allowed")
        else:
            print(func(a, b))

    return wrapper


@only_positive
def add(a, b):
    return a + b


add(10, 20)
add(-5, 10)