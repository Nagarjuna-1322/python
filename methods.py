

# methods and different types of variables in python

    """1. instance method
    2. class method
    3. static method
    """


#class method

class student:
    school = "DAV"  # class variable
    
    def __init__(self, m1, m2, m3):
        self.m1 = m1  # instance variable
        self.m2 = m2  # instance variable
        self.m3 = m3  # instance variable
    
    def avg(self):
        return (self.m1 + self.m2 + self.m3) / 3

s1 = student(34, 56, 78)
s2 = student(89, 90, 78)

print(s1.avg())        

