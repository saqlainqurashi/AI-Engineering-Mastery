# A decorator is a function that 
# extends or modifies the behavior of another function without modifying its original code.


from functools import wraps

def logger(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Function started")
        result = func(*args, **kwargs)
        print("Function completed")
        return result
    return wrapper

@logger
def train():
    print("Training model")

train()



# Iterator take a one element at a time and calls the next element again in next turn
numbers = [10, 20, 30]

iterator = iter(numbers)

print(next(iterator))  # 10
print(next(iterator))  # 20
print(next(iterator))  # 30
print(next(iterator))  # StopIteration