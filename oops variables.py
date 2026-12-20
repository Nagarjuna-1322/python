
#instance variable
class car:
    def __init__(self):
        self.mil = 10
        self.com = "BMW"
        
c1 = car()
c2 = car()


c1.mil = 8


print(c1.com, c1.mil)
print(c2.com, c2.mil)        