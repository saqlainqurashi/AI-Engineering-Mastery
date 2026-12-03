# Functions
# A function is a reusable block of code designed to perform a specific task.


def add(a,b):
    c = a+b
    return c

result = add(5,4)

numbers=[5,4]
print(add(*numbers))

dix={"a":5, "b":4}
print(add(**dix))


def modify(a):
    a = 100

a = 10
modify(a)

print(a)  # 10


# Types of arguments
# Type	                        Example

# Positional	                train("Qwen", 5)
# Keyword	                    train(model="Qwen", epochs=5)
# Default	                    def train(model, epochs=5)
# Variable-length positional	*args
# Variable-length keyword	    **kwargs


def index(*args):
    data=args
    a = data[0]
    print(a)
    return a


data=index((10,20,30))
print(type(data))


def train_model(**kwargs):
    for key, value in kwargs.items():
        print(key, value)

train_model(
    model="Qwen",
    epochs=5,
    learning_rate=0.001
)



# Recusrive function: The function that calls itself

def factorial(n):
    if n==1 or n==0:
        return n
    return n * factorial(n-1)


f=int(input("enter the number"))
print(f"the factorial of the number is {factorial(f)}")
