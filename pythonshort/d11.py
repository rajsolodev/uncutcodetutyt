
def logger(func):
    def wrapper():
        print("Function started")
        func()
        print("Function ended")
    return wrapper

@logger
def say_hello():
    print("Hello World")

say_hello()

