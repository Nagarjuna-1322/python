

# inner class

class student:
    def __init__(self, name, age, rollno):
        self.name = name
        self.age = age
        self.rollno = rollno

        def show(self):
            print(self.name, self.age, self.rollno)
    class address:
        def __init__(self, city, state):
            self.city = city
            self.state = state
            self.show_address()

        def show_address(self):
            print(self.city, self.state)
s1.show()