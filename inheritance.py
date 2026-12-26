

#inheritance in python

#Inheritance allows us to reuse the code of an existing class without writing it again.

# Parent class
class A:
    def feature1(self):
        print("Feature 1 of class A")

    def feature2(self):
        print("Feature 2 of class A")


# Child class inheriting from class A
class B(A):
    def feature3(self):
        print("Feature 3 of class B")


# Creating an object of child class B
b1 = B()

# Accessing parent class methods
b1.feature1()
b1.feature2()

# Accessing child class method
b1.feature3()