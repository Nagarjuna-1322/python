


# shallow copy

from numpy import *

arr1 = array ([1,2,3,4,5,6])

arr2 = arr1.view 

arr1[1] = 7

print(arr1)
print(arr2)


print(id(arr1))
print(id(arr2))



""" prints

[1 2 3 4 5 6]
[1 2 3 4 5 6]

and the addess of thhe elements
"""