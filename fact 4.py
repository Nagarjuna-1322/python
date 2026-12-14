def fact(n):
    if n == 0:
        return 1
    else:
        return n * fact(n - 1)

result = fact(5)

print(result)

#  finding the factorial of a number using recursion. The function fact(n) calculates the factorial of n by multiplying n with the factorial of (n-1) until it reaches the base case where n is 0, at which point it returns 1. The result for fact(5) is printed, which is 120.  