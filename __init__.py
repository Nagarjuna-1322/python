# Creating a class named computer
class computer:

    # Constructor: Automatically executes when an object is created
    def __init__(self, cpu, ram):

        # Assigning values to instance variables
        self.cpu = cpu
        self.ram = ram

    # Method to display computer configuration
    def config(self):

        print("Configuration is:", self.cpu, self.ram)


# Creating the first object
com1 = computer("i5", 16)

# Creating the second object
com2 = computer("ryzen 3", 8)


# Calling the config() method using objects
com1.config()
com2.config()