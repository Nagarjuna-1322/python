

from array import *

arr =array("i",[])

n = int(input("enter the length of the array"))

for i in range(5):
    X = int(input("enter the value"))
    
    
    arr.append(X)
    
    print(arr)
    
    
"""finding the index of an element 
in the array"""


vals = int(input("enter the value of search"))

k = 0

for e in arr:
    
    if e==vals:
        
        print(k)
        k+=1
        
        
        
        """ the code from line 22 to 31
        finds the index number of the element in array"""
        
        
        
        """by avoiding loops to find the index of the elemnt we can also 
        
        use the function like (print(arr.index(vals)))
        
        this prints the direct index oif the element in the array
        without  using the loops """