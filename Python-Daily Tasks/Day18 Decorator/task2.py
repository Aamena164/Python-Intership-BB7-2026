def shout(func):
    def wrapper():
        result = func()
        print(result.upper())
    return wrapper


@shout
def greet():
    return "hello world"


greet()