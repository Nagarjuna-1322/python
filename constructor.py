

# Creating a class named computer
class computer:

    # Constructor: Automatically executes when an object is created
    def __init__(self):

        # Instance variables
        self.name = "NANI"
        self.age = 20

    # Method to update the age
    def update(self):

        self.age = 25

    # Method to compare two objects
    def compare(self, other):

        # Comparing the names of two objects
        if self.name == other.name:
            return True
        else:
            return False


# Creating the first object
c1 = computer()

# Creating the second object
c2 = computer()


# Comparing two objects
if c1.compare(c2):
    print("They are same")
else:
    print("They are different")


# Updating the age of the first object
c1.update()


# Printing the names of both objects
print("C1 Name:", c1.name)
print("C2 Name:", c2.name)


# Printing the ages of both objects
print("C1 Age:", c1.age)
print("C2 Age:", c2.age)