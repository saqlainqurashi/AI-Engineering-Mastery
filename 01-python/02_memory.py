import inspect


# This function will print the current call stack, including the function names, file names, and line numbers.
def function_c():
    frames = inspect.stack()

    for frame in frames:
        print("Function:", frame.function)
        print("File:", frame.filename)
        print("Line:", frame.lineno)
        print("--------------------")


def function_b():
    function_c()


def function_a():
    function_b()


function_a()