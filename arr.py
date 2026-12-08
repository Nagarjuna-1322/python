"""

from array import *

vals = array('i',[2,3,4,5,6])


vals.reverse()
print(vals[0])"""   # multiple line comment

"""
from array import *



vals = array('i',[2,3,4,5,6])
for i in range(5):  
    print(vals[1])"""

from array import *


vals = array('i',[5,6,7,8,9])


newArr = array (vals.typecode ,(a*a for a in vals))

"""it prints the 
squares of the given elements"""

for e in newArr:
    print(e)
