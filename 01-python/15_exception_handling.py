# Exception handling allows a program to handle runtime errors gracefully instead of 
# terminating unexpectedly.

# if try executed it goes to else and if try fails it goes to except and at the end in any case if
# goes to finally

try:
    result = 10 / "a"

except ZeroDivisionError:
    print("Cannot divide by zero")

except TypeError as e:
    print(e)

else:
    print("Result:", result)

finally:
    print("Execution completed")



# Exception	            Cause	                            Example
# TypeError	            Incompatible data                   types	10 + "5"
# ValueError	        Invalid value	                    int("hello")
# IndexError	        Invalid sequence index	            [1, 2][5]
# KeyError	            Dictionary key not found	        data["missing"]
# ZeroDivisionError	    Division by zero	                10 / 0
# NameError	Undefined   variable	                        print(undefined)
# AttributeError	    Attribute does not exist	        "AI".append(1)
# FileNotFoundError	    File does not exist	                open("missing.txt")
# ImportError	        Import fails	                    Invalid module import
# MemoryError	        Memory allocation fails	            Excessive allocation


# Custom Exceptions
# Custom exceptions allow developers to define application-specific errors.

class InvalidDatasetError(Exception):
    print("value error")


def validate_dataset(data):
    if not data:
        raise InvalidDatasetError("Dataset is empty")

    return True


try:
    validate_dataset([])

except InvalidDatasetError as e:
    print(e)


#Problems
class InvalidLearningRateError(Exception):
   pass
def validate_rate(Learning_rate):
    if Learning_rate < 0 or Learning_rate > 1:
        raise InvalidLearningRateError("learning rate should be between 0 and 1")
    else:
        return True

a=float(input("enter the learning rate "))
try:
    validate_rate(a)
    print("everything is fine")
except InvalidLearningRateError as e:
    print(e)
