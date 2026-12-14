

# mapping

nums = [2,3,4,5,6,7,8,9]

double = list(map(lambda x: x * 2, nums))
print(double)  # Output: [4, 6, 8, 10, 12, 14, 16, 18]

reduced = reduce(lambda x, y: x + y, doubles)
print(reduced)  # Output: 44