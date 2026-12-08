def greet_with(name):
    def decorator(func):
        def wrapper():
            print("Hello,", name + "! Before execution")
            func()
            print("Goodbye,", name + "! After execution")

        return wrapper
    return decorator


@greet_with("Student")
def show_report():
    print("Generating report...")


show_report()