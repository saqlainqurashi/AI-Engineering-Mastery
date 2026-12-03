# OOP is an specially technique of programming using Object

# class
# Attribute

# here employee is class and nam is an object when we are assigning a class to someone it 
# become object
class employee:
    name = "anas"
    email = "abcd@gmail.com"
    number = 3134975658

nam=employee()

print(nam.name, nam.email)



# here name is the instance/object attribute and email, number is an class attribute
# instance attribute takes priority over class attribute

class employee:
    name = "anas"
    email = "abcd@gmail.com"
    number = 3134975658

nam=employee()
nam.name = "saqlain"

print(nam.name, nam.email)


# we have to use self for the function creating inside class
class employee:
    name = "anas"
    email = "abcd@gmail.com"
    number = 3134975658

    def getinfo(self):
        print(f"salary of the {self.name} is 12000")


nam=employee()
nam.getinfo()


# If we don't want to pass object inside function we can use static
class employee:
    name = "anas"
    email = "abcd@gmail.com"
    number = 3134975658

    @staticmethod
    def getinfo():
        print(f"salary of the is 12000")


nam=employee()
nam.getinfo()


# _init_ is the dundar method that runs automatically right after creating an object 
class employee:
    name = "anas"
    email = "abcd@gmail.com"
    number = 3134975658

    def __init__(self, name, number, email):
        self.name = name
        self.email = email
        self.number = number
        print("created new object")

    @staticmethod
    def getinfo():
        print(f"salary of the is 12000")


nam=employee("saqlain",3354263913,"efgh@gmail.com")

print(nam.name, nam.email, nam.number)
# dan=employee()



# another example for _init_ and self

class Model:

    def __init__(self, name, accuracy):
        self.name = name
        self.accuracry = accuracy

    def display(self):
        print(f"the model name is {self.name} and accurcary is {self.accuracry}")


model1=Model("cnn", 0.99)
model2=Model('Faster R-CNN', 0.98)

model1.display()
model2.display()
