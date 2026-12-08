def count_calls(func):
    count = 0

    def wrapper():
        nonlocal count
        count += 1
        print("Function called:", count)
        func()

    return wrapper


@count_calls
def display_menu():
    print("Displaying menu")


display_menu()
display_menu()
display_menu()