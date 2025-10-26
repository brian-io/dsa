from math import log10
import math, random

def karatsuba(x, y):
    # the base case for recursion
    if x < 10 or y < 10:
        return x * y

    # Sets n, the number of digits in the highest input number
    n = max(int(log10(x) + 1), int(log10(y) + 1))

    # rounds up n/2
    n_2 = int(math.ceil(n / 2.0))
    # adds 1 if n is odd
    n = n if n % 2 == 0 else n + 1

    # Splits the input numbers
    a, b = divmod(x, 10**n_2)
    c, d = divmod(y, 10**n_2)

    # # applies the three recursive steps
    # ac = karatsuba(a, c)
    # bd = karatsuba(b, d)
    # ad_bc = karatsuba((a+b), (c+d)) - bd - ac

    return a, b, c, d
    # performs multiplication
    return ((10 ** n) * ac) + bd + ((10 ** n_2) * ad_bc)


# def test():
#     for i in range(1000):
#         x = random.randint(1, 10**5)
#         y = random.randint(1, 10**5)
#         expected = x * y
#         result = karatsuba(x, y)
#         if result != expected:
#             return("failed")
#         return('ok')


print(karatsuba(353, 765))