# Inheritance
# Inheritance allows a child class to reuse and extend the attributes and methods of a parent class.

# Type	        Description
# Single	    One child inherits one parent
# Multiple	    One child inherits multiple parents
# Multilevel	A child inherits from another child
# Hierarchical	Multiple children inherit one parent
# Hybrid	    Combination of inheritance types

class employee:
    company = "arbisoft"
    @staticmethod
    def greet():
        print("Good Morning")



class programmer(employee):
    def greeting(self):
        print("hey good morning")


a=programmer()
print(a.greeting(), a.greet(), a.company)



class Model:
    def __init__(self):
        print("this is parent class that is inheriting to CNN class")

class CNN(Model):
    def __init__(self, name, layers):
        super().__init__()
        self.name= name
        self.layers = layers

model = CNN("ResNet", 50)

print(model.name)    # ResNet
print(model.layers)  # 50


class Model:
    def __init__(self,name):
        self.name= name

class CNN(Model):
    def __init__(self, name, layers):
        super().__init__(name)
        self.layers = layers

model = CNN("ResNet", 50)

print(model.name)    # ResNet
print(model.layers)  # 50


# classmethod preserve the original value of attribute while it's defined even instance attribute
class demo:
    a = 1

    @classmethod
    def democlass(cls):
        print(f"The class attribute is {cls.a}")


demo=demo()
demo.a=45
demo.democlass()

# Polymorphism
# Polymorphism allows the same method or interface to exhibit different behavior depending on the object.

class CNN:
    def predict(self):
        print("Image classification")

class LLM:
    def predict(self):
        print("Text generation")

for model in [CNN(), LLM()]:
    model.predict()


# Encapsulation
# Encapsulation bundles data and methods together and provides controlled access to internal state.

class Model:
    def __init__(self):
        self.__accuracy = 0

    def set_accuracy(self, value):
        if 0 <= value <= 1:
            self.__accuracy = value

    def get_accuracy(self):
        return self.__accuracy

model = Model()
model.set_accuracy(0.95)

print(model.get_accuracy())  # 0.95



# Abstraction defines essential behavior without requiring users to know its implementation details.
# You cannot instantiate Model directly while its abstract method remains unimplemented.

from abc import ABC, abstractmethod

class Model(ABC):

    @abstractmethod
    def train(self):
        pass

class CNN(Model):
    def train(self):
        print("Training CNN")

class LLM(Model):
    def train(self):
        print("Training LLM")

CNN().train()
LLM().train()
