
"""
nums = [2,3,4,5,6,7,8,9]

evens = list(filter(lambda x: x % 2 == 0, nums))
print(evens)  # Output: [2, 4, 6, 8]
"""

x = 10
y = 5
result = (lambda x, y: x * y)(x, y)
print(result)
if x % 2 == 0:
    print("Even")   
else:
    print("Odd")